"""Load one mean spectrum per vine from vine_hsi.h5."""
from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

import h5py
import numpy as np
import pandas as pd

HELPERS = Path(__file__).resolve().parent
ROOT = HELPERS.parent
H5_PATH = ROOT / "vine_hsi.h5"
CACHE_DIR = ROOT / "cache"
MEANS_PATH = CACHE_DIR / "leaf_means.npz"
FEATURES_PATH = CACHE_DIR / "leaf_features.npz"
RGB_NM = {"R": 640.0, "G": 550.0, "B": 460.0}  # pseudo-RGB: the band nearest each centre
META_PATH = CACHE_DIR / "meta.parquet"
# Every leaf cube uncompressed (~16 GB), written by build_cube_cache. The HDF5 is gzip-compressed, and
# decompressing all 998 leaves on one core takes ~40 s per training job while the GPU waits.
CUBE_CACHE = CACHE_DIR / "cubes"


def _leaf_pixels(cube: np.ndarray) -> np.ndarray:
    """Keep pixels that are leaf. Background is exactly 0 in every band.

    lines: the number of spatial lines.
    bands: the number of spectral bands.
    samples: the number of spatial samples.
    n_leaf_pixels: the number of non-background pixels.

    :param cube: Reflectance cube as stored in HDF5, shape (lines, bands, samples).
    :type cube: np.ndarray
    :return: Leaf pixels as (n_leaf_pixels, 204) float64 reflectance.
    :rtype: np.ndarray
    """
    # Why NumPy: h5py gives ndarrays. Transpose so a spatial pixel is one row of 204.
    cube_t = np.ascontiguousarray(cube.transpose(0, 2, 1))
    cube_t = np.nan_to_num(cube_t, nan=0.0)
    mask = (cube_t != 0).any(axis=2)
    return cube_t[mask].astype(np.float64) # Apply 2D mask to 3D cube and flatten into an array of all valid pixels (n_leaf_pixels, 204)

def _build() -> tuple[pd.DataFrame, np.ndarray, np.ndarray, np.ndarray]:
    """Walk every vine in the HDF5. Slow (~1 min) only when the cache is missing.

    n: the number of vines.

    :return: meta (n rows), wavelengths (204,), mean spectra (n, 204), glint share (n,).
    :rtype: tuple
    """
    if not H5_PATH.exists():
        raise FileNotFoundError(f"dataset not found: {H5_PATH}")

    rows, means, glints = [], [], []
    with h5py.File(H5_PATH, "r") as h5:
        wavelengths = np.asarray(h5["wavelengths"][:], dtype=np.float64)

        for variety in h5.keys():
            if variety == "wavelengths": 
                continue

            # Iterate over rows for each variety [Baco, Chardonnay, Vidal, Cab Franc]
            for row_name in h5[variety].keys():
                # Iterate over vines for each row
                for vine_name in h5[variety][row_name].keys():

                    # Get the data for the current vine
                    g = h5[variety][row_name][vine_name]

                    # Get the leaf pixels for the current vine
                    px = _leaf_pixels(np.asarray(g["cube"]))
                    
                    means.append(px.mean(0))    # axis 0 is the height so we are taking mean of all average reflectance values for each band and then adding them to the means list

                    # Find highest reflectance value for each leaf that are greater than 1.0 and then take the mean of all those values
                    # Glint is the proportion of leaf pixels that have a reflectance value greater than 1.0
                    glints.append(float((px.max(1) > 1.0).mean()))
                    
                    rows.append({
                        "path": f"{variety}/{row_name}/{vine_name}",
                        "variety": str(g.attrs.get("variety", variety)),
                        "row": str(g.attrs.get("row", row_name)),
                        "vine": int(g.attrs.get("vine", str(vine_name).lstrip("V"))),
                        "red_blotch": int(g.attrs.get("red_blotch", -1)),
                        "leafroll3": int(g.attrs.get("leafroll3", -1)),
                    })

    meta = pd.DataFrame(rows)
    X = np.stack(means) # Stack the means into a 2D array of shape (n_leaf_pixels, 204)

    glint = np.asarray(glints, dtype=np.float64) # Convert it to a numpy array

    # HDF5 key order is not variety/row/vine; permute so table and spectra stay aligned.
    meta["_i"] = np.arange(len(meta))
    meta = meta.sort_values(["variety", "row", "vine"]).reset_index(drop=True)  # Basically, make sure this sort does not change order
    perm = meta["_i"].to_numpy()
    meta = meta.drop(columns=["_i"])

    # Return the metadata, wavelengths, mean spectra, and glint
    return meta, wavelengths, X[perm], glint[perm]


def _save(meta: pd.DataFrame, wavelengths: np.ndarray, X: np.ndarray, glint: np.ndarray) -> None:
    """Write the leaf-mean table and spectra to cache/.

    n: the number of vines.

    :param meta: Labels, n rows, one per vine.
    :type meta: pd.DataFrame
    :param wavelengths: Band centres in nm, shape (204,).
    :type wavelengths: np.ndarray
    :param X: Mean reflectance, shape (n, 204).
    :type X: np.ndarray
    :param glint: Share of leaf pixels with any band > 1.0, shape (n,).
    :type glint: np.ndarray
    """
    CACHE_DIR.mkdir(exist_ok=True)
    meta.to_parquet(META_PATH)
    np.savez(MEANS_PATH, mean=X, glint=glint, wavelengths=wavelengths, path=np.array(meta.path))


def _load_cache() -> tuple[pd.DataFrame, np.ndarray, np.ndarray, np.ndarray] | None:
    """Return the cached table, or None if it is missing or out of date.

    n: the number of vines.

    :return: meta (n rows), wavelengths (204,), mean spectra (n, 204), glint (n,), or None.
    :rtype: tuple | None
    """
    if not (MEANS_PATH.exists() and META_PATH.exists()):
        return None
    meta = pd.read_parquet(META_PATH)
    d = np.load(MEANS_PATH, allow_pickle=True)
    if list(d["path"]) != list(meta.path):
        return None
    # Labels can change while the cubes stay the same (e.g. virus retests), so check them too.
    if H5_PATH.exists() and not np.array_equal(_h5_labels(meta.path), meta[["red_blotch", "leafroll3"]].to_numpy()):
        return None
    return meta, d["wavelengths"], d["mean"], d["glint"]


def _h5_labels(paths) -> np.ndarray:
    """Read each leaf's red_blotch and leafroll3 attributes from the HDF5 (no cubes, so it takes about a second).

    n: the number of leaves asked for.

    :param paths: Leaf paths as in the HDF5, e.g. "Vidal/R1/V1", length n.
    :type paths: Iterable[str]
    :return: (n, 2) int labels: red_blotch, leafroll3 (-1 where missing).
    :rtype: np.ndarray
    """
    with h5py.File(H5_PATH, "r") as h5:
        return np.array([[int(h5[p].attrs.get("red_blotch", -1)), int(h5[p].attrs.get("leafroll3", -1))]
                         for p in paths])


def load_example_cube(path: str = "Baco/R1/V1"):
    """Load one vine cube for pipeline figures.

    lines, samples: spatial size of this cube.
    bands: 204.

    :param path: HDF5 group path variety/row/vine.
    :type path: str
    :return: cube (lines, samples, 204), wavelengths (204,), leaf-mean (204,), path.
    :rtype: tuple
    """
    if not H5_PATH.exists():
        raise FileNotFoundError(f"dataset not found: {H5_PATH}")
    variety, row_name, vine_name = path.split("/")
    with h5py.File(H5_PATH, "r") as h5:
        wavelengths = np.asarray(h5["wavelengths"][:], dtype=np.float64)
        g = h5[variety][row_name][vine_name]
        # Why NumPy: h5py gives ndarrays. Spatial pixel is the last axis after this transpose.
        cube = np.ascontiguousarray(np.asarray(g["cube"]).transpose(0, 2, 1))
        cube = np.nan_to_num(cube, nan=0.0).astype(np.float64)
    mask = (cube != 0).any(axis=2)
    mean = cube[mask].mean(0)
    return cube, wavelengths, mean, path


def load_capture_ids(paths) -> np.ndarray:
    """Return the camera image (capture) each leaf was cut from.

    leaf_sources.csv matched every leaf to its capture by exact pixel values. Leaves per
    image: Baco 2, Cab Franc and Vidal 5, Chardonnay 4 in row R1 (the last image has 2)
    and 5 in rows R2-R5.

    n: the number of leaves asked for.

    :param paths: Leaf paths as in load_cubes, e.g. "Chardonnay/R1/V1", length n.
    :type paths: Iterable[str]
    :return: Capture id per leaf, length n.
    :rtype: np.ndarray
    """
    table = pd.read_csv(HELPERS / "leaf_sources.csv")
    # "Chardonnay/R1/1/1.img" in the table is "Chardonnay/R1/V1" in the HDF5.
    parts = table.leaf.str.split("/", expand=True)
    capture = dict(zip(parts[0] + "/" + parts[1] + "/V" + parts[2], table.capture_id))
    return np.array([capture[p] for p in paths])


def load_leaf_sizes() -> tuple[pd.DataFrame, np.ndarray]:
    """Return each leaf's size, in the same order as load_dataset.

    n: the number of vines.

    :return: meta (n rows) and sizes (n, 3): leaf pixel count, height, width.
    :rtype: tuple
    """
    meta, _wavelengths, _means, _glint = load_dataset()
    sizes = np.empty((len(meta), 3))
    with h5py.File(H5_PATH, "r") as h5:
        for i, path in enumerate(meta.path):
            # Stored as (lines, bands, samples); a leaf pixel is non-zero in some band.
            cube = np.nan_to_num(np.asarray(h5[path]["cube"]), nan=0.0)
            sizes[i] = (cube != 0).any(axis=1).sum(), cube.shape[0], cube.shape[2]
    return meta, sizes


def _read_cube(g: h5py.Group) -> np.ndarray:
    """Read one leaf's cube from the HDF5, as load_cubes returns it.

    :param g: The leaf's HDF5 group.
    :type g: h5py.Group
    :return: (204, lines, samples) float32 reflectance, C-contiguous, background exactly 0.
    :rtype: np.ndarray
    """
    # Why NumPy: h5py gives ndarrays. Bands first, as torch convolutions expect (C, H, W).
    cube = np.asarray(g["cube"], dtype=np.float32).transpose(1, 0, 2)
    return np.ascontiguousarray(np.nan_to_num(cube, nan=0.0))


def _h5_key() -> dict:
    """Size and modification time of the HDF5. The cube cache is used only while both match.

    :return: {"h5_bytes": ..., "h5_mtime_ns": ...}.
    :rtype: dict
    """
    st = H5_PATH.stat()
    return {"h5_bytes": st.st_size, "h5_mtime_ns": st.st_mtime_ns}


def _cube_cache_ok(cache: Path) -> bool:
    """Check whether a cube cache folder was built from the current HDF5.

    :param cache: The folder build_cube_cache wrote.
    :type cache: Path
    :return: True if its manifest matches the HDF5's size and modification time.
    :rtype: bool
    """
    f = cache / "manifest.json"
    return f.exists() and json.loads(f.read_text()).get("key") == _h5_key()


def build_cube_cache(cache: Path = CUBE_CACHE) -> int:
    """Write every leaf cube, uncompressed, to <cache>/<variety>/<row>/<vine>.npy.

    The files go to a temporary folder first. Each one is read back and compared bit for bit with
    the HDF5 read. Only when every leaf matches does the folder, manifest included, replace
    the old cache. A job that starts meanwhile reads the HDF5 as before.

    :param cache: Where the cache lives (default cache/cubes).
    :type cache: Path
    :return: The number of leaves written.
    :rtype: int
    :raises RuntimeError: if a file read back differs from the HDF5.
    """
    tmp = cache.with_name(cache.name + ".tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    n = 0
    with h5py.File(H5_PATH, "r") as h5:
        for variety in (k for k in h5.keys() if isinstance(h5[k], h5py.Group)):   # skips "wavelengths"
            for row_name in h5[variety].keys():
                for vine_name in h5[variety][row_name].keys():
                    a = _read_cube(h5[variety][row_name][vine_name])
                    f = tmp / variety / row_name / f"{vine_name}.npy"
                    f.parent.mkdir(parents=True, exist_ok=True)
                    np.save(f, a)
                    b = np.load(f)
                    if not (b.dtype == a.dtype and b.shape == a.shape and b.flags.c_contiguous
                            and np.array_equal(a.view(np.uint32), b.view(np.uint32))):
                        raise RuntimeError(f"cube cache differs from the HDF5 at {variety}/{row_name}/{vine_name}")
                    n += 1
    (tmp / "manifest.json").write_text(json.dumps({"key": _h5_key(), "leaves": n}) + "\n")
    shutil.rmtree(cache, ignore_errors=True)
    os.replace(tmp, cache)
    return n


def load_cubes(variety: str, cache: Path | None = None) -> tuple[pd.DataFrame, list[np.ndarray]]:
    """Load every whole-leaf cube of one variety, in the same row order as load_dataset.

    The cubes come from the uncompressed cube cache when it was built from the current HDF5
    (the same arrays, bit for bit), otherwise from the HDF5. Labels always come from the HDF5.

    n: the number of vines of this variety.
    lines, samples: spatial size of each cube (different for every leaf).

    :param variety: Variety name as in the HDF5, e.g. "Chardonnay".
    :type variety: str
    :param cache: Cube cache folder (default CUBE_CACHE).
    :type cache: Path | None
    :return: meta (n rows: path, row, vine, red_blotch, leafroll3) and n cubes, each
        (204, lines, samples) float32 reflectance with background exactly 0.
    :rtype: tuple
    """
    if not H5_PATH.exists():
        raise FileNotFoundError(f"dataset not found: {H5_PATH}")
    cache = CUBE_CACHE if cache is None else cache
    cached = _cube_cache_ok(cache)
    rows, cubes = [], []
    with h5py.File(H5_PATH, "r") as h5:
        for row_name in h5[variety].keys():
            for vine_name in h5[variety][row_name].keys():
                g = h5[variety][row_name][vine_name]
                f = cache / variety / row_name / f"{vine_name}.npy"
                cubes.append(np.load(f) if cached and f.exists() else _read_cube(g))
                rows.append({
                    "path": f"{variety}/{row_name}/{vine_name}",
                    "row": str(g.attrs.get("row", row_name)),
                    "vine": int(g.attrs.get("vine", str(vine_name).lstrip("V"))),
                    "red_blotch": int(g.attrs.get("red_blotch", -1)),
                    "leafroll3": int(g.attrs.get("leafroll3", -1)),
                })
    meta = pd.DataFrame(rows)
    # Same order as load_dataset (variety, row, vine), so leaf i matches its mean spectrum.
    order = meta.sort_values(["row", "vine"]).index.to_numpy()
    return meta.loc[order].reset_index(drop=True), [cubes[i] for i in order]


def load_dataset() -> tuple[pd.DataFrame, np.ndarray, np.ndarray, np.ndarray]:
    """Return one row per vine, from cache when it is valid.

    :return: meta (998 rows), wavelengths (204,), mean (998, 204), glint (998,).
    :rtype: tuple
    """
    cached = _load_cache()
    if cached is not None:
        return cached
    meta, wavelengths, X, glint = _build()
    _save(meta, wavelengths, X, glint)
    return meta, wavelengths, X, glint


def rgb_band_indices(wavelengths: np.ndarray) -> np.ndarray:
    """Index of the band nearest each RGB centre (RGB_NM), in R, G, B order.

    :param wavelengths: Band centres in nm, shape (204,).
    :type wavelengths: np.ndarray
    :return: Band indices, length 3.
    :rtype: np.ndarray
    """
    return np.array([int(np.abs(wavelengths - nm).argmin()) for nm in RGB_NM.values()])


def _build_features(meta: pd.DataFrame, wavelengths: np.ndarray) -> dict:
    """Average each leaf's normalized pixels, exactly as the CNN input is normalized.

    Each cube is stored in float16, the leaf mask is taken from all 204 bands, and the pixels are
    normalized by helpers.cnn_common.normalize_pixels, as pad_to_canvas and the CNNs' preprocess do;
    the average over the leaf's pixels is taken in float64. The CNN's pooling leaves out the leaf
    margin, this average does not. Slow (~1 min) only when the cache is missing.

    n: the number of leaves.

    :return: {"snv": (n, 204) float64, "chromaticity": (n, 3) float64}.
    """
    import torch
    from .cnn_common import normalize_pixels
    rgb = torch.as_tensor(rgb_band_indices(wavelengths))
    out = {"snv": [], "chromaticity": []}
    with h5py.File(H5_PATH, "r") as h5:
        for path in meta.path:
            cube = np.nan_to_num(np.asarray(h5[path]["cube"], dtype=np.float32), nan=0.0).transpose(1, 0, 2)
            x = torch.from_numpy(np.ascontiguousarray(cube)).half()[None]   # (1, 204, H, W), as on the canvas
            m = (x != 0).any(dim=1, keepdim=True).float()
            leaf = m[0, 0].bool()
            for norm, xb in (("snv", x), ("chromaticity", x[:, rgb])):
                z = normalize_pixels(xb, m, norm)[0]                        # (d, H, W) float32
                out[norm].append(z[:, leaf].double().mean(1).numpy())
    return {k: np.stack(v) for k, v in out.items()}


def load_leaf_features(bands: str) -> np.ndarray:
    """Logistic-regression features: each leaf's average of its normalized pixels, in load_dataset order.

    bands="all": per-pixel SNV over 204 bands; bands="rgb": per-pixel normalized rgb over the 3 RGB
    bands (helpers.cnn_common.PIXEL_NORM). Cached in cache/leaf_features.npz, rebuilt when the leaf
    table or the labels change.

    n: the number of leaves (998).

    :param bands: "all" or "rgb".
    :type bands: str
    :return: Features, shape (n, 204) or (n, 3) float64.
    :rtype: np.ndarray
    """
    from .cnn_common import PIXEL_NORM
    meta, wavelengths, _means, _glint = load_dataset()
    if FEATURES_PATH.exists():
        d = np.load(FEATURES_PATH, allow_pickle=True)
        if list(d["path"]) == list(meta.path) and np.array_equal(d["labels"], meta[["red_blotch", "leafroll3"]].to_numpy()):
            return d[PIXEL_NORM[bands]]
    f = _build_features(meta, wavelengths)
    CACHE_DIR.mkdir(exist_ok=True)
    np.savez(FEATURES_PATH, path=np.array(meta.path), labels=meta[["red_blotch", "leafroll3"]].to_numpy(), **f)
    return f[PIXEL_NORM[bands]]
