# Blender Curve JSON Exporter

A Blender add-on that exports curves to JSON format, similar to the [gltf_curve_exporter](https://github.com/utsuboco/gltf_curve_exporter) but with JSON output instead of GLTF.

## Features

- Export Blender curve objects (Bezier, Poly, NURBS) to JSON format
- Export mesh edge loops as curves
- Support for both selected objects and all objects in the scene
- Configurable export options
- Preserves curve properties including handles, weights, and spline types

## Installation

1. Download the `__init__.py` file
2. In Blender, go to **Edit > Preferences > Add-ons**
3. Click **Install** and select the `__init__.py` file
4. Enable the add-on by checking the box next to "Import-Export: Curve JSON Exporter"

## Usage

1. Create or select curve objects in your Blender scene
2. Go to **File > Export > Curve JSON (.json)**
3. Choose your export options:
   - **Export Selected**: Only export selected objects
   - **Export Mesh Edge Loops**: Export edge loops from mesh objects as curves
   - **Export Curve Objects**: Export actual curve objects
4. Choose a file location and click **Export Curve JSON**

## JSON Output Format

The exported JSON file contains:

```json
{
  "metadata": {
    "version": "1.0.0",
    "exporter": "Blender Curve JSON Exporter",
    "blender_version": "4.0.0",
    "curve_count": 2
  },
  "curves": [
    {
      "name": "Curve",
      "type": "CURVE",
      "dimensions": 3,
      "splines": [
        {
          "type": "BEZIER",
          "use_cyclic_u": false,
          "points": [
            {
              "co": [0.0, 0.0, 0.0],
              "handle_left": [-1.0, 0.0, 0.0],
              "handle_right": [1.0, 0.0, 0.0],
              "handle_left_type": "AUTO",
              "handle_right_type": "AUTO"
            }
          ]
        }
      ]
    }
  ]
}
```

## Supported Curve Types

- **Bezier Curves**: Exports control points and handle information
- **Poly Curves**: Exports vertex positions and weights
- **NURBS Curves**: Exports control points, weights, and NURBS-specific properties
- **Mesh Edge Loops**: Converts mesh edge loops to poly curves

## Requirements

- Blender 3.0 or later
- No additional dependencies required

## License

This add-on is provided as-is for educational and development purposes.

