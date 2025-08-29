#!/usr/bin/env python3
"""
Convert PNG charts to SVG format for better scalability in research papers.
Requires: cairosvg or svglib for conversion
"""

import os
import subprocess
import sys

def check_dependencies():
    """Check if required dependencies are available"""
    try:
        import cairosvg
        return "cairosvg"
    except ImportError:
        try:
            import svglib
            return "svglib"
        except ImportError:
            return None

def convert_with_cairosvg(png_file, svg_file):
    """Convert PNG to SVG using cairosvg"""
    try:
        from cairosvg import svg2png, png2svg
        # Note: cairosvg primarily converts SVG to PNG, not PNG to SVG
        # This is a limitation - we'll use an alternative approach
        print(f"Warning: cairosvg cannot convert PNG to SVG directly")
        return False
    except Exception as e:
        print(f"Error with cairosvg: {e}")
        return False

def convert_with_imagemagick(png_file, svg_file):
    """Convert PNG to SVG using ImageMagick"""
    try:
        cmd = ["convert", png_file, svg_file]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            return True
        else:
            print(f"ImageMagick error: {result.stderr}")
            return False
    except FileNotFoundError:
        print("ImageMagick not found. Install with: brew install imagemagick")
        return False
    except Exception as e:
        print(f"Error with ImageMagick: {e}")
        return False

def convert_with_potrace(png_file, svg_file):
    """Convert PNG to SVG using potrace (requires bitmap input)"""
    try:
        # First convert PNG to PBM (portable bitmap)
        pbm_file = png_file.replace('.png', '.pbm')
        cmd1 = ["convert", png_file, pbm_file]
        result1 = subprocess.run(cmd1, capture_output=True, text=True)
        
        if result1.returncode == 0:
            # Then convert PBM to SVG using potrace
            cmd2 = ["potrace", pbm_file, "-s", "-o", svg_file]
            result2 = subprocess.run(cmd2, capture_output=True, text=True)
            
            # Clean up temporary PBM file
            os.remove(pbm_file)
            
            if result2.returncode == 0:
                return True
            else:
                print(f"Potrace error: {result2.stderr}")
                return False
        else:
            print(f"ImageMagick PBM conversion error: {result1.stderr}")
            return False
            
    except FileNotFoundError:
        print("Potrace not found. Install with: brew install potrace")
        return False
    except Exception as e:
        print(f"Error with potrace: {e}")
        return False

def main():
    """Main conversion function"""
    print("PNG to SVG Conversion Tool")
    print("=" * 40)
    
    # Check for PNG files
    png_files = [f for f in os.listdir('.') if f.endswith('.png')]
    
    if not png_files:
        print("No PNG files found in current directory")
        return
    
    print(f"Found {len(png_files)} PNG files:")
    for f in png_files:
        print(f"  - {f}")
    
    # Check dependencies
    dependency = check_dependencies()
    print(f"\nAvailable conversion method: {dependency}")
    
    # Try different conversion methods
    conversion_methods = [
        ("ImageMagick", convert_with_imagemagick),
        ("Potrace", convert_with_potrace),
    ]
    
    successful_conversions = 0
    
    for method_name, method_func in conversion_methods:
        print(f"\nTrying {method_name} conversion...")
        
        for png_file in png_files:
            svg_file = png_file.replace('.png', '.svg')
            
            if method_func(png_file, svg_file):
                print(f"  ✓ Converted {png_file} to {svg_file}")
                successful_conversions += 1
            else:
                print(f"  ✗ Failed to convert {png_file}")
    
    print(f"\nConversion Summary:")
    print(f"  Total PNG files: {len(png_files)}")
    print(f"  Successfully converted: {successful_conversions}")
    
    if successful_conversions == 0:
        print("\nNo conversions successful. Recommendations:")
        print("1. Install ImageMagick: brew install imagemagick")
        print("2. Install Potrace: brew install potrace")
        print("3. Use online converters for individual files")
        print("4. Keep PNG format (300 DPI is publication quality)")

if __name__ == "__main__":
    main()
