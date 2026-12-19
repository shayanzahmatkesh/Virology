# Medical Virology Portal — Build & Maintenance Makefile
PYTHON ?= python
PORT ?= 8000

.PHONY: all svgs mindmaps serve validate clean

all: svgs mindmaps

svgs:
	$(PYTHON) python/fix_svgs.py

mindmaps:
	$(PYTHON) python/generate_mindmaps.py

serve:
	$(PYTHON) python/server.py $(PORT)

validate:
	$(PYTHON) python/validate_portal.py

clean:
	rm -rf exports/mindmaps/*
