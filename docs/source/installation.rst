Installation Instructions
=========================

.. toctree::
    :maxdepth: -1

Katana is designed first and foremost as a Python module. It is installed with
`uv <https://docs.astral.sh/uv/>`_, which also provides Python 3.12 if you don't have it. There are a number of binary
dependencies which individual units depend on. When running Katana, you will be notified of these dependencies if they
are missing. A short list is provided below, but may not be up to date depending on the units currently installed.

Binary Dependencies
-------------------

Depending on your distribution, installation methods will differ. In general, you will require the following packages:

- uv (see the `installation guide <https://docs.astral.sh/uv/getting-started/installation/>`_)
- a C++ compiler and pkg-config
- libffi-dev
- libssl-dev
- pandoc
- libgmp3-dev
- libzbar-dev
- tesseract-ocr
- xsel
- libpoppler-cpp-dev
- libmpc-dev
- libenchant-2-dev

If you are using Ubuntu, these requirements can be installed with the following ``apt`` command::

    sudo apt install -y build-essential pkg-config libffi-dev libssl-dev pandoc libgmp3-dev libzbar-dev \
        tesseract-ocr xsel libpoppler-cpp-dev libmpc-dev libenchant-2-dev

Installation on other distributions may differ (e.g. ``yum`` for CentOS, ``pacman`` for Arch, etc). Also, the names
of individual packages may differ. Consult your distribution package manager for locating these dependencies.

Installing Katana
-----------------

To install both the Katana module and Read-Evaluate-Print-Loop (REPL) interpreter, clone the
repository and sync it with uv::

    git clone https://github.com/melintobias/katana-uv.git
    cd katana-uv
    uv sync

This will install Katana and all of its Python dependencies in a virtual environment in ``.venv``.

External Unit Dependencies
--------------------------

On your first few runs of Katana, you may find that you receive dependency errors related to binaries not present
on your system. These dependencies are specific to the units you have installed. The default units used by Katana have
the following system dependencies. Installation of these packages varies by package and distribution. Consult your
distribution documentation for further assistance in installing them.

- exiftool
- steghide
- stegsnow
- zsteg
- jsteg
- node
- binwalk
- foremost
- unzip
- npiet
- tcpflow
- git
- apktool
- tesseract
- qpdf
- pdfinfo
- pdfimages
- strings
