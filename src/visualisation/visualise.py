#!/usr/bin/env python3
import panel as pn
import pygwalker as pyg

pn.extension()

@pn.cache()
def create_pygwalker_dashboard(df, spec_json_path=None):
    walker = pyg.walk(df, kernel_computation=True)

    pyg_html = walker.to_html(df)

    return pyg_html

