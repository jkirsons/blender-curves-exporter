"""
Test script for the Curve JSON Exporter add-on
This script creates sample curves in Blender for testing the exporter
"""

import bpy
import bmesh
import math

def clear_scene():
    """Clear all objects from the scene"""
    # Make sure we're in object mode
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    
    # Select all objects and delete them
    for obj in bpy.data.objects:
        obj.select_set(True)
    bpy.ops.object.delete(use_global=False)

def create_bezier_curve():
    """Create a sample Bezier curve"""
    # Make sure we're in object mode first
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0))
    curve = bpy.context.active_object
    curve.name = "TestBezierCurve"
    
    # Modify the curve to make it more interesting
    spline = curve.data.splines[0]
    spline.bezier_points[0].co = (0, 0, 0)
    spline.bezier_points[0].handle_left = (-1, -1, 0)
    spline.bezier_points[0].handle_right = (1, 1, 0)
    
    spline.bezier_points[1].co = (3, 2, 1)
    spline.bezier_points[1].handle_left = (2, 1, 0)
    spline.bezier_points[1].handle_right = (4, 3, 2)
    
    return curve

def create_poly_curve():
    """Create a sample Poly curve"""
    # Make sure we're in object mode first
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    
    bpy.ops.curve.primitive_bezier_circle_add(location=(5, 0, 0))
    curve = bpy.context.active_object
    curve.name = "TestPolyCurve"
    
    # Convert to poly curve
    curve.data.splines[0].type = 'POLY'
    
    return curve

def create_nurbs_curve():
    """Create a sample NURBS curve"""
    # Make sure we're in object mode first
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    
    bpy.ops.curve.primitive_nurbs_curve_add(location=(0, 5, 0))
    curve = bpy.context.active_object
    curve.name = "TestNURBSCurve"
    
    # Modify the NURBS curve
    spline = curve.data.splines[0]
    spline.points[0].co = (0, 0, 0, 1)
    spline.points[1].co = (1, 1, 0, 1)
    spline.points[2].co = (2, 0, 1, 1)
    spline.points[3].co = (3, 1, 0, 1)
    
    return curve

def create_mesh_with_edge_loops():
    """Create a mesh with edge loops for testing"""
    # Make sure we're in object mode first
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    
    bpy.ops.mesh.primitive_cube_add(location=(5, 5, 0))
    mesh = bpy.context.active_object
    mesh.name = "TestMeshWithLoops"
    
    # Enter edit mode and create some edge loops
    bpy.context.view_layer.objects.active = mesh
    bpy.ops.object.mode_set(mode='EDIT')
    
    # Select all edges
    bpy.ops.mesh.select_all(action='SELECT')
    
    # Create edge loops using subdivide
    bpy.ops.mesh.subdivide(number_cuts=2)
    
    # Return to object mode
    bpy.ops.object.mode_set(mode='OBJECT')
    
    return mesh

def create_test_scene():
    """Create a complete test scene with various curve types"""
    clear_scene()
    
    # Create different types of curves
    bezier_curve = create_bezier_curve()
    poly_curve = create_poly_curve()
    nurbs_curve = create_nurbs_curve()
    mesh_with_loops = create_mesh_with_edge_loops()
    
    print("Test scene created with:")
    print(f"- Bezier curve: {bezier_curve.name}")
    print(f"- Poly curve: {poly_curve.name}")
    print(f"- NURBS curve: {nurbs_curve.name}")
    print(f"- Mesh with edge loops: {mesh_with_loops.name}")
    
    return [bezier_curve, poly_curve, nurbs_curve, mesh_with_loops]

def test_export():
    """Test the export functionality"""
    # Make sure the add-on is enabled
    try:
        bpy.ops.export_curve.json('INVOKE_DEFAULT')
        print("Export dialog opened successfully")
    except Exception as e:
        print(f"Error opening export dialog: {e}")
        print("Make sure the Curve JSON Exporter add-on is installed and enabled")

if __name__ == "__main__":
    print("Creating test scene...")
    test_objects = create_test_scene()
    
    print("\nTo test the exporter:")
    print("1. Go to File > Export > Curve JSON (.json)")
    print("2. Choose your export options")
    print("3. Select a file location and export")
    
    # Uncomment the line below to automatically open the export dialog
    # test_export()
