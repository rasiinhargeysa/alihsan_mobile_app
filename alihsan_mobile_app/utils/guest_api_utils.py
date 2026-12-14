"""Helpers for mobile app API methods whitelisted with allow_guest=True.

Document hooks and server scripts often call other whitelisted methods or check
permissions against the session user. Running those operations while temporarily
switching to Administrator avoids Guest permission failures while restoring the
original session user afterward.
"""

from contextlib import contextmanager

import frappe


@contextmanager
def run_as_administrator():
    prev_user = frappe.session.user
    try:
        frappe.set_user("Administrator")
        yield
    finally:
        frappe.set_user(prev_user)
