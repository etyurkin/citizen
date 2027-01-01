import pathlib
def test_android_files_exist():
    root = pathlib.Path("android")
    assert (root / "app/src/main/AndroidManifest.xml").exists()
    assert (root / "app/src/main/java/org/citizen/MainActivity.kt").exists()
    assert (root / "build.gradle").exists()
if __name__ == "__main__":
    test_android_files_exist(); print("1 test passed")
