import sys
import os

# Add project root to path
sys.path.append(r"c:\Users\lenovo\Desktop\Python\python-repo\Quant-App")

try:
    from app import app
    print("Successfully imported app.")
    
    # Check routes
    print("Routes:")
    found_analytics = False
    for route in app.routes:
        if hasattr(route, "path"):
            print(f"- {route.path} ({route.name})")
            if "/api/analytics/{symbol}" in route.path:
                found_analytics = True
    
    if found_analytics:
        print("\nVerification SUCCESS: App initializes and route exists.")
    else:
        print("\nVerification FAILED: Route not found.")

except Exception as e:
    print(f"\nVerification FAILED: {e}")
