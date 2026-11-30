# -*- coding: utf-8 -*-
"""Compact rendering of the existing figures for the summary booklet."""
import figs

DEFAULT = 0.74
SCALES = {
    'shifts4': 1.0,        # drawn small natively
    'circular': 1.0, 'value_stick': 1.0, 'value_stick4': 1.0,   # fixed-size drawings
}


def install():
    for name, fn in list(figs.FIGS.items()):
        def wrapped(fn=fn, name=name):
            figs.Graph.SCALE = SCALES.get(name, DEFAULT)
            try:
                return fn()
            finally:
                figs.Graph.SCALE = 1.0
        figs.FIGS[name] = wrapped
