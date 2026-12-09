import math
from rubicon.objc import ObjCClass, NSRect, NSPoint, NSSize, objc_method
from rubicon.objc.runtime import load_library

# Load Apple frameworks dynamically
appkit = load_library("AppKit")
quartz = load_library("QuartzCore")

# Objective-C classes
NSApplication = ObjCClass("NSApplication")
NSWindow = ObjCClass("NSWindow")
NSColor = ObjCClass("NSColor")
NSBezierPath = ObjCClass("NSBezierPath")
CAShapeLayer = ObjCClass("CAShapeLayer")
CABasicAnimation = ObjCClass("CABasicAnimation")
NSObject = ObjCClass("NSObject")


def cgcolor(r, g, b, a=1.0):
    return NSColor.colorWithRed_green_blue_alpha_(r, g, b, a).CGColor


def create_star_cgpath(center_x, center_y, outer_r, inner_r, points=5):
    path = NSBezierPath.bezierPath()
    for i in range(points * 2):
        radius = outer_r if i % 2 == 0 else inner_r
        angle = (i * math.pi / points) - (math.pi / 2)
        pt = NSPoint(
            center_x + radius * math.cos(angle),
            center_y + radius * math.sin(angle),
        )
        if i == 0:
            path.moveToPoint_(pt)
        else:
            path.lineToPoint_(pt)
    path.closePath()
    return path.CGPath


class AppDelegate(NSObject):
    @objc_method
    def applicationShouldTerminateAfterLastWindowClosed_(self, sender) -> bool:
        return True


def main():
    app = NSApplication.sharedApplication
    app.setActivationPolicy_(0)  # NSApplicationActivationPolicyRegular
    delegate = AppDelegate.alloc().init()
    app.setDelegate_(delegate)

    # Create window
    rect = NSRect(NSPoint(200, 200), NSSize(400, 400))
    style = (1 << 0) | (1 << 1) | (1 << 2)  # Titled | Closable | Miniaturizable
    window = NSWindow.alloc().initWithContentRect_styleMask_backing_defer_(
        rect, style, 2, False  # 2 = NSBackingStoreBuffered
    )
    window.setTitle_("Christmas Star - Rubicon-ObjC")

    # Enable Core Animation layer backing on the root view
    view = window.contentView
    view.setWantsLayer_(True)
    view.layer.setBackgroundColor_(cgcolor(0.05, 0.07, 0.16, 1.0))

    # Create the star CAShapeLayer
    star = CAShapeLayer.layer()
    star.setBounds_(NSRect(NSPoint(0, 0), NSSize(220, 220)))
    star.setPosition_(NSPoint(200, 200))
    star.setPath_(create_star_cgpath(110, 110, 100, 42))

    # Gold fill, bright border, and soft glow
    star.setFillColor_(cgcolor(1.0, 0.84, 0.0, 1.0))
    star.setStrokeColor_(cgcolor(1.0, 0.96, 0.7, 1.0))
    star.setLineWidth_(3.0)
    star.setShadowColor_(cgcolor(1.0, 0.8, 0.1, 1.0))
    star.setShadowRadius_(18.0)
    star.setShadowOpacity_(0.9)
    star.setShadowOffset_(NSSize(0, 0))

    # Continuous 360-degree GPU rotation
    spin = CABasicAnimation.animationWithKeyPath_("transform.rotation.z")
    spin.setFromValue_(0.0)
    spin.setToValue_(2.0 * math.pi)
    spin.setDuration_(6.0)
    spin.setRepeatCount_(float("inf"))
    star.addAnimation_forKey_(spin, "spinAnimation")

    view.layer.addSublayer_(star)

    window.makeKeyAndOrderFront_(None)
    app.activateIgnoringOtherApps_(True)
    app.run()


if __name__ == "__main__":
    main()
