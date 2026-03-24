"""
path_normalizer.py

Recursively renames files and folders within a given directory:
  - Folders -> kebab-case  (e.g. "My Folder" -> "my-folder")
  - Files   -> snake_case  (e.g. "My File.TXT" -> "my_file.txt")

Compatible with Windows, macOS, and Linux.

Usage:
    python path_normalizer.py <folder_path>
"""

import os
import re
import sys


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def to_kebab_case(name: str) -> str:
    """Convert a folder name to kebab-case.

    Example: 'My Folder Name' -> 'my-folder-name'
    """
    name = name.strip()
    name = re.sub(r"[\s_]+", "-", name)   # spaces/underscores -> hyphens
    name = re.sub(r"[^\w-]", "", name)    # strip non-alphanumeric (except hyphens)
    name = re.sub(r"-+", "-", name)       # collapse multiple hyphens
    return name.lower()


def to_snake_case(name: str) -> str:
    """Convert a filename (without extension) to snake_case.

    Example: 'My File Name' -> 'my_file_name'
    """
    name = name.strip()
    name = re.sub(r"[\s\-]+", "_", name)  # spaces/hyphens -> underscores
    name = re.sub(r"[^\w]", "", name)     # strip non-alphanumeric (except underscores)
    name = re.sub(r"_+", "_", name)       # collapse multiple underscores
    return name.lower()


def safe_rename(old_path: str, new_path: str) -> None:
    """Rename a file or folder, skipping if already correctly named.

    On case-insensitive systems (Windows, macOS default), renaming
    'File.txt' -> 'file.txt' requires a temporary intermediate step
    to avoid a no-op or collision error.
    """
    if old_path == new_path:
        return

    # Handle case-insensitive systems where paths may appear equal
    if old_path.lower() == new_path.lower():
        temp_path = old_path + "_tmp_rename"
        os.rename(old_path, temp_path)
        os.rename(temp_path, new_path)
    else:
        os.rename(old_path, new_path)


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

def rename_contents(folder_path: str) -> None:
    """Walk the directory tree and rename all files and folders.

    Uses bottom-up traversal (topdown=False) so child paths are renamed
    before their parents, preventing broken references.
    """
    for root, dirs, files in os.walk(folder_path, topdown=False):

        # Rename files to snake_case
        for file_name in files:
            stem, ext = os.path.splitext(file_name)
            new_name = to_snake_case(stem) + ext.lower()

            old_path = os.path.join(root, file_name)
            new_path = os.path.join(root, new_name)
            safe_rename(old_path, new_path)

        # Rename folders to kebab-case
        for dir_name in dirs:
            new_name = to_kebab_case(dir_name)

            old_path = os.path.join(root, dir_name)
            new_path = os.path.join(root, new_name)
            safe_rename(old_path, new_path)


def rename_root(folder_path: str) -> str:
    """Rename the root folder itself to kebab-case.

    Returns the new root path.
    """
    parent, root_name = os.path.split(os.path.abspath(folder_path))
    new_root_name = to_kebab_case(root_name)
    new_root_path = os.path.join(parent, new_root_name)

    safe_rename(folder_path, new_root_path)
    return new_root_path


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python rename_paths.py <folder_path>")
        sys.exit(1)

    folder_path = sys.argv[1]

    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid directory.")
        sys.exit(1)

    print(f"Renaming contents of: {folder_path}")
    rename_contents(folder_path)

    new_root = rename_root(folder_path)
    print(f"Done. Root folder renamed to: {new_root}")


if __name__ == "__main__":
    main()
