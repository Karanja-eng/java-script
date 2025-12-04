# main.py
"""
Main script to design reinforced concrete beams (simply supported, continuous, cantilever, curved)
according to BS 8110.
"""

from .simplySupportedBeam import design_simply_supported_beam
from .Continuous import design_continuous_beam
from .Contilever import design_cantilever_beam
from .curved import design_curved_beam

def main():
    print("Reinforced Concrete Beam Design to BS 8110")
    print("1. Simply Supported Beam")
    print("2. Continuous Beam")
    print("3. Cantilever Beam")
    print("4. Curved Beam")
    choice = input("Select beam type (1, 2, 3, or 4): ")

    if choice == "1":
        span = float(input("Enter effective span (m): "))
        dead_load = float(input("Enter characteristic dead load (kN/m): "))
        imposed_load = float(input("Enter characteristic imposed load (kN/m): "))
        fcu = float(input("Enter concrete characteristic strength, fcu (N/mm²): "))
        fy = float(input("Enter steel yield strength, fy (N/mm²): "))
        exposure_class = input("Enter exposure class (e.g., XC2): ")
        design_simply_supported_beam(span, dead_load, imposed_load, fcu, fy, exposure_class)

    elif choice == "2":
        num_spans = int(input("Enter number of spans: "))
        spans = [float(input(f"Enter length of span {i+1} (m): ")) for i in range(num_spans)]
        dead_loads = [float(input(f"Enter dead load for span {i+1} (kN/m): ")) for i in range(num_spans)]
        imposed_loads = [float(input(f"Enter imposed load for span {i+1} (kN/m): ")) for i in range(num_spans)]
        fcu = float(input("Enter concrete characteristic strength, fcu (N/mm²): "))
        fy = float(input("Enter steel yield strength, fy (N/mm²): "))
        exposure_class = input("Enter exposure class (e.g., XC2): ")
        design_continuous_beam(spans, dead_loads, imposed_loads, fcu, fy, exposure_class)

    elif choice == "3":
        span = float(input("Enter cantilever span (m): "))
        dead_load = float(input("Enter characteristic dead load (kN/m): "))
        imposed_load = float(input("Enter characteristic imposed load (kN/m): "))
        fcu = float(input("Enter concrete characteristic strength, fcu (N/mm²): "))
        fy = float(input("Enter steel yield strength, fy (N/mm²): "))
        exposure_class = input("Enter exposure class (e.g., XC2): ")
        design_cantilever_beam(span, dead_load, imposed_load, fcu, fy, exposure_class)

    elif choice == "4":
        radius = float(input("Enter radius of curvature (m): "))
        arc_length = float(input("Enter arc length (m): "))
        dead_load = float(input("Enter characteristic dead load (kN/m): "))
        imposed_load = float(input("Enter characteristic imposed load (kN/m): "))
        fcu = float(input("Enter concrete characteristic strength, fcu (N/mm²): "))
        fy = float(input("Enter steel yield strength, fy (N/mm²): "))
        exposure_class = input("Enter exposure class (e.g., XC2): ")
        support_type = input("Enter support type (fixed or pinned): ").lower()
        design_curved_beam(radius, arc_length, dead_load, imposed_load, fcu, fy, exposure_class, support_type)

    else:
        print("Invalid choice. Please select 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()