bl_info = {
    "name": "Curve JSON Exporter",
    "author": "Your Name",
    "version": (1, 0, 0),
    "blender": (3, 0, 0),
    "location": "File > Export > Curve JSON (.json)",
    "description": "Export curves to JSON format",
    "warning": "",
    "doc_url": "",
    "category": "Import-Export",
}

import bpy
import json
from bpy_extras.io_utils import ExportHelper
from bpy.props import StringProperty, BoolProperty, EnumProperty
from bpy.types import Operator
import mathutils
import math


def get_curve_data(curve_obj):
    """Extract curve data from a curve object"""
    curve = curve_obj.data
    
    curve_data = {
        "name": curve_obj.name,
        "object_type": "CURVE",
        "dimensions": getattr(curve, 'dimensions', 3),
        "splines": []
    }
    
    for spline in curve.splines:
        spline_data = {
            "type": spline.type,
            "use_cyclic_u": spline.use_cyclic_u,
            "use_cyclic_v": getattr(spline, 'use_cyclic_v', False),
            "points": []
        }
        
        if spline.type == 'BEZIER':
            for point in spline.bezier_points:
                point_data = {
                    "co": [point.co.x, point.co.y, point.co.z],
                    "handle_left": [point.handle_left.x, point.handle_left.y, point.handle_left.z],
                    "handle_right": [point.handle_right.x, point.handle_right.y, point.handle_right.z],
                    "handle_left_type": point.handle_left_type,
                    "handle_right_type": point.handle_right_type,
                    "tilt": point.tilt,
                    "radius": point.radius
                }
                spline_data["points"].append(point_data)
        elif spline.type == 'POLY':
            for point in spline.points:
                point_data = {
                    "co": [point.co.x, point.co.y, point.co.z],
                    "weight": point.weight,
                    "tilt": point.tilt,
                    "radius": point.radius
                }
                spline_data["points"].append(point_data)
        elif spline.type == 'NURBS':
            for point in spline.points:
                point_data = {
                    "co": [point.co.x, point.co.y, point.co.z],
                    "weight": point.weight,
                    "tilt": point.tilt,
                    "radius": point.radius
                }
                spline_data["points"].append(point_data)
            
            spline_data["order_u"] = spline.order_u
            spline_data["order_v"] = getattr(spline, 'order_v', 1)
            spline_data["use_endpoint_u"] = spline.use_endpoint_u
            spline_data["use_endpoint_v"] = getattr(spline, 'use_endpoint_v', False)
            spline_data["use_bezier_u"] = spline.use_bezier_u
            spline_data["use_bezier_v"] = getattr(spline, 'use_bezier_v', False)
        
        curve_data["splines"].append(spline_data)
    
    return curve_data


class EXPORT_OT_curve_json(Operator, ExportHelper):
    """Export curves to JSON format"""
    bl_idname = "export_curve.json"
    bl_label = "Export Curve JSON"
    bl_options = {'PRESET', 'UNDO'}

    filename_ext = ".json"
    filter_glob: StringProperty(
        default="*.json",
        options={'HIDDEN'},
    )

    export_selected: BoolProperty(
        name="Export Selected",
        description="Export only selected objects",
        default=False,
    )

    export_curve_objects: BoolProperty(
        name="Export Curve Objects",
        description="Export actual curve objects",
        default=True,
    )

    def execute(self, context):
        curves_data = []
        
        try:
            # Get objects to export
            if self.export_selected:
                objects = context.selected_objects
            else:
                objects = context.scene.objects
            
            # Export curve objects
            if self.export_curve_objects:
                for obj in objects:
                    if obj.type == 'CURVE':
                        try:
                            curve_data = get_curve_data(obj)
                            curves_data.append(curve_data)
                        except Exception as e:
                            self.report({'WARNING'}, f"Failed to export curve '{obj.name}': {str(e)}")
            
        except Exception as e:
            self.report({'ERROR'}, f"Export failed: {str(e)}")
            return {'CANCELLED'}
        
        # Create the final JSON structure
        export_data = {
            "metadata": {
                "version": "1.0.0",
                "exporter": "Blender Curve JSON Exporter",
                "blender_version": bpy.app.version_string,
                "curve_count": len(curves_data)
            },
            "curves": curves_data
        }
        
        # Write to file
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        self.report({'INFO'}, f"Exported {len(curves_data)} curves to {self.filepath}")
        return {'FINISHED'}

    def invoke(self, context, event):
        if not self.filepath:
            self.filepath = "curves.json"
        return super().invoke(context, event)


def menu_func_export(self, context):
    self.layout.operator(EXPORT_OT_curve_json.bl_idname, text="Curve JSON (.json)")


def register():
    bpy.utils.register_class(EXPORT_OT_curve_json)
    bpy.types.TOPBAR_MT_file_export.append(menu_func_export)


def unregister():
    bpy.utils.unregister_class(EXPORT_OT_curve_json)
    bpy.types.TOPBAR_MT_file_export.remove(menu_func_export)


if __name__ == "__main__":
    register()
