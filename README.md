> [!NOTE]
> **This is a modified fork of [JohnHammond/katana](https://github.com/JohnHammond/katana)
> that uses [uv](https://docs.astral.sh/uv/) for setup.** It is not affiliated with
> or maintained by the original authors. Changes made in December 2026:
>
> - `pyproject.toml` and `uv.lock` replace `setup.py` and the `requirements.txt` files.
> - Katana runs on Python 3.12, which uv downloads if you don't have it.
> - `pycryptodome` replaces `pycrypto`, which no longer installs correctly.
> - `gmpy` is gone, along with its unused import in the `crypto.rsa` unit. It doesn't
>   build on Python 3.12.
> - `cmd2`, `dulwich`, `matplotlib`, `primefac`, `pycryptodome`, `pypdf2` and `setuptools`
>   are held at versions that work with Katana's code.
> - Image resizing and directory monitoring work with current `pillow` and `watchdog`.
> - Katana falls back to the `en_US` dictionary when the locale has none, as in containers.
> - The `web.git` unit no longer crashes when a site exposes its git index.
> - The `crypto.quipqiup` unit uses quipqiup.com's current API.
> - `gnureadline` is added so that tab completion works with uv's Python.
> - `argparse`, `dbus-python`, `notify2` and `wheel` are removed because Katana doesn't
>   need them, and Sphinx is only installed for building the documentation.
> - The Docker image, GitLab CI job and installation docs use uv.
>
> Katana's own code is otherwise unchanged.

[![Run on Repl.it](https://repl.it/badge/github/JohnHammond/katana)](https://repl.it/github/JohnHammond/katana)
Katana
==============

> John Hammond | Caleb Stewart | February 18th, 2019

-----------------

**Documentation:** [https://ctf-katana.readthedocs.io](https://ctf-katana.readthedocs.io)

This repository attempts to offer code and material to automate 
"running through the check-list" or hitting the "low-hanging fruit" in a 
Capture the Flag challenge. It is meant to act as a utility to help an 
individual _do things they might __otherwise forget to do__._

A lot of the context and ideas from this stem from the living document at 
[https://github.com/JohnHammond/ctf-katana](https://github.com/JohnHammond/ctf-katana)

Katana is written in Python 3.

**Please note that this project is not heavily maintained.**

DISCLAIMER
----------

**Katana will _automatically_ run code and do _potentially_ "malicious" things
to its target.** It may throw SQL injection, it may try test for local file
inclusion, uploading web shells or finding a means of remote code execution. 
**DO NOT, by any means, run this utility against ANYTHING that you do not have
explicit permission and authorization to test.**

We do not claim responsibility or involvement for anything you break or any 
trouble you may get into by using this tool.

Getting Started
---------------

Katana needs Python 3.12 and some system packages. uv takes care of Python and the
virtual environment.

**On Ubuntu**

```
sudo apt update
sudo apt-get install -y build-essential pkg-config libffi-dev libssl-dev pandoc \
	libgmp3-dev libzbar-dev tesseract-ocr xsel libpoppler-cpp-dev libmpc-dev \
	ruby libenchant-2-dev apktool nodejs groff binwalk \
	foremost tcpflow poppler-utils exiftool steghide stegsnow bison ffmpeg \
	libgd-dev less
```

**Setup**

[Install uv](https://docs.astral.sh/uv/getting-started/installation/), then run:

```
git clone https://github.com/melintobias/katana-uv.git
cd katana-uv
uv sync
```

This creates a virtual environment in `.venv` with the locked dependencies. You
don't need to activate it: `uv run katana` runs Katana inside it.

If things seemed to go wrong during your installation, and you just want a clean
slate, delete `.venv` and run `uv sync` again.

After installation, Katana will still require multiple external dependencies.
The installation of each of these depends on your distribution and package
manager, so an easier solution is to run Katana through Docker. You can read
more about this in the [`docker/`](docker/) directory.


Usage
----------------

Whenever Katana runs, it creates a `results` directory where it stores its 
findings and **artifacts** (files et. al.) that may be generated from units.

Katana will not run if the `results` directory already exists. You can
have Katana automatically remove the `results` directory before it runs with
the `--force` command-line argument.

```bash
uv run katana --force -f "FLAG{.*?}" "RkxBR3t0aGlzX2lzX2FfYmFzZTY0X2ZsYWd9"
```

Known issues
---------------
`enchant.errors.DictNotFoundError` -- Install an English dictionary, such as `hunspell-en-us` on Ubuntu

Framework Methodology
---------------------

Katana works with a "boss -> worker" topology. One thread (the boss) spins off
other threads (the workers) and returns the results once they have all 
completed. Each worker is called a "unit". The unit is what actually goes 
about and accomplishes the task.

To add functionality to Katana, you simply need to create units. 
The boss will then handle them appropriately.

You can read more about it in the `docs` directory.

Contributing
------------

If you would like to contribute to Katana, please see [`CONTRIBUTING.md`](CONTRIBUTING.md)

Thank You and Credits
-------------------------

As we got further along in development, we asked members of my Discord server 
if they would like to assist in creating units. The following is a list of 
units that were contributions from these members and their names, to offer our
 kudos and thank you. This project would not be what it is without your help!

```
crypto.dna - voidUpdate, Zwedgy
crypto.t9 - Zwedgy, r4j
esoteric.ook - Liikt
esoteric.cow - Drnkn
stego.audio_spectrogram - Zwedgy
stego.dtmf_decoder - Zwedgy
stego.whitespace - l14ck3r0x01
hash.md5 - John Kazantzis
esoteric.jsfuck - Zwedgy
crypto.playfair - voidUpdate
crypto.nato_phonetic - voidUpdate
```
