extends Node3D

# Test script to verify the BlenderCurveImporter works with the provided JSON
# Attach this to a Node3D in your scene

@export var json_file_path: String = "res://curves.json"
@export var test_specific_curves: bool = true

var curve_importer: BlenderCurveImporter

func _ready():
	print("=== Testing BlenderCurveImporter ===")
	test_import()

func test_import():
	"""Test the importer with the provided JSON file"""
	curve_importer = BlenderCurveImporter.new()
	curve_importer.name = "TestImporter"
	
	# Connect signals
	curve_importer.import_completed.connect(_on_import_completed)
	curve_importer.import_failed.connect(_on_import_failed)
	
	add_child(curve_importer)
	
	# Test importing specific curves
	if test_specific_curves:
		var curves_to_test = ["Cross Section", "Track Curve"]
		print("Testing import of specific curves: ", curves_to_test)
		curve_importer.import_curves_from_json(json_file_path, curves_to_test)
	else:
		print("Testing import of all curves")
		curve_importer.import_curves_from_json(json_file_path)

func _on_import_completed(curve_count: int):
	print("✅ Import completed successfully!")
	print("Imported " + str(curve_count) + " curves")
	
	# Print details about imported curves
	var curves = curve_importer.get_imported_curves()
	for i in range(curves.size()):
		var curve = curves[i]
		print("Curve " + str(i) + ":")
		print("  Points: " + str(curve.get_point_count()))
		print("  Length: " + str(curve.get_baked_length()))
		if curve.get_point_count() > 0:
			print("  First point: " + str(curve.get_point_position(0)))
			print("  Last point: " + str(curve.get_point_position(curve.get_point_count() - 1)))
		print("---")

func _on_import_failed(error_message: String):
	print("❌ Import failed: " + error_message)

# Test function to verify curve data
func test_curve_data():
	"""Test accessing curve data after import"""
	if curve_importer == null:
		print("No importer available")
		return
	
	var curves = curve_importer.get_imported_curves()
	print("=== Curve Data Test ===")
	print("Total curves: " + str(curves.size()))
	
	for i in range(curves.size()):
		var curve = curves[i]
		print("Curve " + str(i) + " details:")
		print("  Point count: " + str(curve.get_point_count()))
		print("  Baked length: " + str(curve.get_baked_length()))
		
		# Test sampling at different distances
		var length = curve.get_baked_length()
		if length > 0:
			var sample_25 = curve.sample_baked(length * 0.25)
			var sample_50 = curve.sample_baked(length * 0.5)
			var sample_75 = curve.sample_baked(length * 0.75)
			print("  Sample at 25%: " + str(sample_25))
			print("  Sample at 50%: " + str(sample_50))
			print("  Sample at 75%: " + str(sample_75))
		print("---")
