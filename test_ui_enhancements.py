# test_ui_enhancements.py — Test UI enhancements

import tkinter as tk
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_animation_engine():
    """Test animation engine"""
    from ui.animations import AnimationManager, Animation

    manager = AnimationManager()
    anim = manager.create_animation("test", 1.0, "ease_in_out_quad")

    assert manager is not None
    assert anim is not None
    print("[OK] Animation engine works")

def test_particle_system():
    """Test particle system"""
    from ui.particles import ParticleSystem

    root = tk.Tk()
    root.withdraw()
    canvas = tk.Canvas(root, width=100, height=100)

    ps = ParticleSystem(canvas)
    ps.emit_water_drops(50, 50, 5)

    assert ps is not None
    root.destroy()
    print("[OK] Particle system works")

def test_effects():
    """Test visual effects"""
    from ui.effects import GlowEffect, ShadowEffect, GradientEffect

    root = tk.Tk()
    root.withdraw()
    canvas = tk.Canvas(root, width=100, height=100)

    glow = GlowEffect(canvas)
    shadow = ShadowEffect(canvas)
    gradient = GradientEffect(canvas)

    assert glow is not None
    assert shadow is not None
    assert gradient is not None
    root.destroy()
    print("[OK] Visual effects work")

def test_ui_imports():
    """Test all UI module imports"""
    from ui.clock_window import ClockWindow, CircleIndicator, GaugeIndicator, SystemMetricCard
    from ui.reminder_window import ReminderWindow, AnimatedIcon
    from ui.water_panel import WaterPanel
    from core.weather_service import WeatherService

    icon, desc = WeatherService._weather_code_to_icon(0)
    assert icon == "☀"
    assert desc == "晴朗"

    assert ClockWindow is not None
    assert ReminderWindow is not None
    assert WaterPanel is not None
    print("[OK] All UI modules import correctly")

if __name__ == "__main__":
    print("Testing UI enhancements...")
    print()

    tests = [
        test_animation_engine,
        test_particle_system,
        test_effects,
        test_ui_imports,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"[FAIL] {test.__name__} failed: {e}")
            failed += 1

    print()
    print(f"Results: {passed} passed, {failed} failed")

    if failed == 0:
        print("All tests passed! [OK]")
    else:
        print("Some tests failed! [FAIL]")
        sys.exit(1)
