import math
import Cocoa
import Quartz


def create_star_path(center_x, center_y, outer_r, inner_r, points=5):
    path = Quartz.CGPathCreateMutable()
    for i in range(points * 2):
        radius = outer_r if i % 2 == 0 else inner_r
        angle = (i * math.pi / points) - (math.pi / 2)
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        if i == 0:
            Quartz.CGPathMoveToPoint(path, None, x, y)
        else:
            Quartz.CGPathAddLineToPoint(path, None, x, y)
    Quartz.CGPathCloseSubpath(path)
    return path


def main():
    app = Cocoa.NSApplication.sharedApplication()
    app.setActivationPolicy_(Cocoa.NSApplicationActivationPolicyRegular)

    # Create window
    rect = Cocoa.NSMakeRect(200, 200, 400, 400)
    style = (
        Cocoa.NSWindowStyleMaskTitled
        | Cocoa.NSWindowStyleMaskClosable
        | Cocoa.NSWindowStyleMaskMiniaturizable
    )
    window = Cocoa.NSWindow.alloc().initWithContentRect_styleMask_backing_defer_(
        rect, style, Cocoa.NSBackingStoreBuffered, False
    )
    window.setTitle_("Christmas Star - PyObjC")

    # Enable Core Animation layer backing on the root view
    view = window.contentView()
    view.setWantsLayer_(True)
    view.layer().setBackgroundColor_(
        Quartz.CGColorCreateGenericRGB(0.05, 0.07, 0.16, 1.0)
    )

    # Create the star CAShapeLayer
    star = Quartz.CAShapeLayer.layer()
    star.setBounds_(Quartz.CGRectMake(0, 0, 220, 220))
    star.setPosition_(Quartz.CGPointMake(200, 200))
    star.setPath_(create_star_path(110, 110, 100, 42))

    # Gold fill, bright border, and soft glow
    star.setFillColor_(Quartz.CGColorCreateGenericRGB(1.0, 0.84, 0.0, 1.0))
    star.setStrokeColor_(Quartz.CGColorCreateGenericRGB(1.0, 0.96, 0.7, 1.0))
    star.setLineWidth_(3.0)
    star.setShadowColor_(Quartz.CGColorCreateGenericRGB(1.0, 0.8, 0.1, 1.0))
    star.setShadowRadius_(18.0)
    star.setShadowOpacity_(0.9)
    star.setShadowOffset_(Quartz.CGSizeMake(0, 0))

    # Continuous 360-degree GPU rotation
    spin = Quartz.CABasicAnimation.animationWithKeyPath_("transform.rotation.z")
    spin.setFromValue_(0.0)
    spin.setToValue_(2.0 * math.pi)
    spin.setDuration_(6.0)
    spin.setRepeatCount_(float("inf"))
    star.addAnimation_forKey_(spin, "spinAnimation")

    view.layer().addSublayer_(star)

    window.makeKeyAndOrderFront_(None)
    app.activateIgnoringOtherApps_(True)
    app.run()


if __name__ == "__main__":
    main()
