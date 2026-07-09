import time

def startup():

    print("=" * 45)
    print("         ARC v0.1.0")
    print("    Adaptive Reasoning Core")
    print("=" * 45)

    modules = [
        "Brain",
        "Memory",
        "Planner",
        "Mac Controls"
    ]

    for module in modules:
        print(f"\nLoading {module}...")
        time.sleep(0.5)
        print(f"✓ {module} Ready")

    print("\nARC is ready.\n")