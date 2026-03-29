=====================
wqdms-interface
=====================

A reusable Django application that provides ready-to-use configurations

.. contents:: Table of Contents
   :depth: 2
   :local:


Requirements
============

- Python ≥ 3.12
- Django ≥ 6.0

Runtime dependencies (installed automatically):

- ``django-filter`` ≥ 25
- ``djangorestframework`` ≥ 3.16

Runtime dependencies available for spatialite:

- ``libspatialite-dev`` (Debian/Ubuntu)
- ``spatialite-devel`` (Fedora/CentOS)
- ``libspatialite`` (macOS)
- ``libgdal-dev`` (Debian/Ubuntu)
- ``libgeos-dev`` (Debian/Ubuntu)
- ``libproj-dev`` (Debian/Ubuntu)
- ``libsqlite3-mod-spatialite`` (Debian/Ubuntu)
- ``libopenblas-dev`` (Debian/Ubuntu)

Installation
============

Install from PyPI:

.. code-block:: bash

   pip install wqdms-interface

Or via `uv <https://docs.astral.sh/uv/>`_:

.. code-block:: bash

   uv add wqdms-interface
