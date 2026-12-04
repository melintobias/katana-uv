Documentation
============

You can find Katana's documentation online and published at 
[https://ctf-katana.readthedocs.io](https://ctf-katana.readthedocs.io).

Katana's documentation is built with [Sphinx](http://www.sphinx-doc.org/).

We use docstrings so that we can take advantage of the `autodoc` extension. When you build the documentation, you can view it in a web browser with the very pretty [ReadTheDocs](https://readthedocs.org/) theme.

Building Documentation
----------------------

The auto-generated documention pulls can be created with the `Makefile` included in this folder. 
**In this /docs directory**, you can run the command:

```
uv run --group docs make html
```

When that is finished, you can `firefox build/html/index.html` to view the documentation.

The `docs` dependency group installs Sphinx and its theme.