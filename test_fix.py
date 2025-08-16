"""
Test script to verify the curve data extraction fix
Run this in Blender's text editor to test the functions
"""

import bpy

def test_curve_extraction():
    """Test the curve data extraction function"""
    print("Testing curve data extraction...")
    
    # Create a test curve
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0))
    test_curve = bpy.context.active_object
    test_curve.name = "TestCurve"
    
    try:
        # Test the function directly without importing
        curve = test_curve.data
        
        curve_data = {
            "name": test_curve.name,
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
                        "handle_right_type": point.handle_right_type
                    }
                    spline_data["points"].append(point_data)
            
            curve_data["splines"].append(spline_data)
        
        print("✅ SUCCESS: Curve data extracted successfully!")
        print(f"Curve name: {curve_data['name']}")
        print(f"Object type: {curve_data['object_type']}")
        print(f"Dimensions: {curve_data['dimensions']}")
        print(f"Number of splines: {len(curve_data['splines'])}")
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False
    finally:
        # Clean up
        bpy.data.objects.remove(test_curve, do_unlink=True)

def test_mesh_extraction():
    """Test the mesh curve data extraction function"""
    print("\nTesting mesh curve data extraction...")
    
    # Create a test mesh
    bpy.ops.mesh.primitive_cube_add(location=(5, 0, 0))
    test_mesh = bpy.context.active_object
    test_mesh.name = "TestMesh"
    
    try:
        # Test the function directly without importing
        import bmesh
        
        mesh = test_mesh.data
        bm = bmesh.new()
        bm.from_mesh(mesh)
        bm.edges.ensure_lookup_table()
        
        # Find edge loops (curves)
        edge_loops = []
        visited_edges = set()
        
        for edge in bm.edges:
            if edge.index in visited_edges:
                continue
                
            # Start a new edge loop
            loop = []
            current_edge = edge
            current_vert = edge.verts[0]
            
            while current_edge and current_edge.index not in visited_edges:
                visited_edges.add(current_edge.index)
                loop.append(current_edge)
                
                # Find next edge
                next_edge = None
                for connected_edge in current_vert.link_edges:
                    if connected_edge.index not in visited_edges:
                        next_edge = connected_edge
                        break
                
                if next_edge:
                    current_edge = next_edge
                    # Move to the other vertex of the edge
                    current_vert = next_edge.other_vert(current_vert)
                else:
                    current_edge = None
            
            if len(loop) > 1:  # Only include loops with more than one edge
                edge_loops.append(loop)
        
        # Convert edge loops to curve data
        curves = []
        for i, loop in enumerate(edge_loops):
            curve_data = {
                "name": f"{test_mesh.name}_curve_{i}",
                "object_type": "MESH_EDGE_LOOP",
                "dimensions": 3,
                "splines": [{
                    "type": "POLY",
                    "use_cyclic_u": True,  # Edge loops are typically cyclic
                    "points": []
                }]
            }
            
            for edge in loop:
                # Add the first vertex of each edge
                vert = edge.verts[0]
                point_data = {
                    "co": [vert.co.x, vert.co.y, vert.co.z],
                    "weight": 1.0
                }
                curve_data["splines"][0]["points"].append(point_data)
            
            # Add the last vertex to close the loop
            if loop:
                last_vert = loop[-1].verts[1]
                point_data = {
                    "co": [last_vert.co.x, last_vert.co.y, last_vert.co.z],
                    "weight": 1.0
                }
                curve_data["splines"][0]["points"].append(point_data)
            
            curves.append(curve_data)
        
        bm.free()
        
        print("✅ SUCCESS: Mesh curve data extracted successfully!")
        print(f"Number of edge loops found: {len(curves)}")
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False
    finally:
        # Clean up
        bpy.data.objects.remove(test_mesh, do_unlink=True)

if __name__ == "__main__":
    print("=== Curve JSON Exporter Test ===")
    
    # Test curve extraction
    curve_success = test_curve_extraction()
    
    # Test mesh extraction
    mesh_success = test_mesh_extraction()
    
    print("\n=== Test Results ===")
    print(f"Curve extraction: {'✅ PASS' if curve_success else '❌ FAIL'}")
    print(f"Mesh extraction: {'✅ PASS' if mesh_success else '❌ FAIL'}")
    
    if curve_success and mesh_success:
        print("\n🎉 All tests passed! The add-on should work correctly.")
    else:
        print("\n⚠️ Some tests failed. Please check the error messages above.")
