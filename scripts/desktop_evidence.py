# SPDX-License-Identifier: MPL-2.0
"""Require the current compiled browser behavior, independent of retired UI tests."""
from desktop_addons import ADDONS


def verified_integration(report):
    required = {
        'Retired companion is absent',
        'Default page zoom remains 100%',
        'Visible ordered controls in nav-bar',
        'Visible ordered controls in TabsToolbar',
        'Read Firefox compressed session and read-only Places, excluding private tabs',
        'Read Chrome SNSS and bookmarks and portable JSON',
        'Preview is read-only and import preserves bookmark ancestry',
        'Imported pinned tab in a separate Firefox window without replacing the source window',
        'Import available in preferences and requires a preview',
        'Shipped policies lock local inference and model-backed tools off',
        'Official hash-pinned uBlock Origin blocks a real script request while the normal page still runs',
        'Native toolbar editor opens from the new preferences control',
    }
    required.update('Active signed or built-in extension ' + slug for slug in ADDONS)
    return report.get('mode') == 'compiled-fork' and required <= set(report.get('passed', []))
