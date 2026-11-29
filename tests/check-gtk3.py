#!/usr/bin/env python3
# Developer-only test using the system GTK3 shared library, no PyGObject required.
import ctypes as c, pathlib
from ctypes.util import find_library
lib=c.CDLL(find_library('gtk-3')); g=c.CDLL(find_library('gobject-2.0'))
lib.gtk_init_check.argtypes=[c.c_void_p,c.c_void_p];lib.gtk_init_check.restype=c.c_int
assert lib.gtk_init_check(None,None), 'Run under an X display, e.g. xvfb-run'
lib.gtk_css_provider_new.restype=c.c_void_p
lib.gtk_css_provider_load_from_path.argtypes=[c.c_void_p,c.c_char_p,c.POINTER(c.c_void_p)];lib.gtk_css_provider_load_from_path.restype=c.c_int
g.g_object_unref.argtypes=[c.c_void_p]
for f in sorted((pathlib.Path(__file__).resolve().parents[1]/'themes').glob('*/gtk-3.0/*.css')):
    provider=lib.gtk_css_provider_new(); err=c.c_void_p()
    assert lib.gtk_css_provider_load_from_path(provider,str(f).encode(),c.byref(err)), str(f)
    g.g_object_unref(provider); print('PASS',f.relative_to(f.parents[3]))
