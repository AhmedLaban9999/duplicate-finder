"""Creates 'Duplicate Finder.aprx' next to this file with the toolbox, a map and a
default geodatabase, starting from ArcGIS Pro's own Blank.aprx.
Run with ArcGIS Pro's Python (Install.bat does it)."""
import json
import os
import shutil
import sys
import zipfile
from pathlib import Path

import arcpy

HERE = Path(__file__).resolve().parent
APRX = HERE / "Duplicate Finder.aprx"
PYT = HERE / "DuplicateFinder.pyt"
GDB = HERE / "Workspace.gdb"
ATBX = HERE / "Workspace.atbx"

install = Path(arcpy.GetInstallInfo()["InstallDir"])
blank = install / "Resources" / "ArcToolBox" / "Services" / "routingservices" / "data" / "Blank.aprx"
if not blank.exists():
    sys.exit(f"Blank.aprx not found at {blank}")

if APRX.exists():
    bak = APRX.with_suffix(".aprx.bak")
    shutil.copy2(APRX, bak)
    print(f"Existing project backed up to {bak.name}")
tmp = HERE / "_blank_copy.aprx"
shutil.copy2(blank, tmp)
src = arcpy.mp.ArcGISProject(str(tmp))
src.saveACopy(str(APRX))
del src
os.remove(tmp)

if not arcpy.Exists(str(GDB)):
    arcpy.management.CreateFileGDB(str(HERE), GDB.name)

aprx = arcpy.mp.ArcGISProject(str(APRX))
for lay in aprx.listLayouts():
    aprx.deleteItem(lay)
for m in aprx.listMaps():
    aprx.deleteItem(m)
m = aprx.createMap("Duplicate Customers", "MAP")
try:
    m.addBasemap("Streets")
except Exception:  # noqa: BLE001  (offline / no portal)
    pass
m.spatialReference = arcpy.SpatialReference(3857)

if not ATBX.exists():  # empty project toolbox (an .atbx is a zip with a JSON manifest)
    with zipfile.ZipFile(ATBX, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("toolbox.content", json.dumps(
            {"version": "1.0", "alias": "workspace", "displayname": "Workspace", "toolsets": {}}, indent=4))
aprx.updateToolboxes([
    {"toolboxPath": str(ATBX), "isDefaultToolbox": True},
    {"toolboxPath": str(PYT), "isDefaultToolbox": False},
])
aprx.defaultGeodatabase = str(GDB)
aprx.updateFolderConnections([
    {"connectionString": str(HERE), "alias": "Duplicate Finder", "isHomeFolder": True},
])
aprx.save()
print(f"Project ready: {APRX}")
print("Toolboxes:", [t["toolboxPath"] for t in aprx.toolboxes])
