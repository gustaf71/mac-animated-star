import math
from pyobjus import autoclass, protocol
from pyobjus.dylib_manager import load_framework, INCLUDE

load_framework(INCLUDE.AppKit)
load_framework(INCLUDE.QuartzCore)

NSApplication = autoclass("NSApplication")
NSWindow = autoclass("NSWindow")
NSColor = autoclass("NSColor")
NSNumber = autoclass("NSNumber")
CATextLayer = autoclass("CATextLayer")
CABasicAnimation = autoclass("CABasicAnimation")
NSObject = autoclass("NSObject")
NSString = autoclass("NSString")


def nsstr(text):
    return NSString.stringWithUTF8String_(text)


def cgcolor(r, g, b, a=1.0):
    return NSColor.colorWithRed_green_blue_alpha_(r, g, b, a).CGColor()


class AppDelegate(NSObject):
    @protocol("NSApplicationDelegate")
    def applicationShouldTerminateAfterLastWindowClosed_(self, sender):
        return True


def main():
    app = NSApplication.sharedApplication()
    app.setActivationPolicy_(0)
    delegate = AppDelegate.alloc().init()
    app.setDelegate_(delegate)

    window = NSWindow.alloc().init()
    window.setStyleMask_((1 << 0) | (1 << 1) | (1 << 2))
    window.setTitle_(nsstr("Christmas Star - Pyobjus"))

    view = window.contentView
    view.widthAnchor.constraintEqualToConstant_(400.0).setActive_(True)
    view.heightAnchor.constraintEqualToConstant_(400.0).setActive_(True)

    view.setWantsLayer_(True)
    view.layer.setBackgroundColor_(cgcolor(0.05, 0.07, 0.16, 1.0))

    # Pure Objective-C CATextLayer (zero ctypes structs or pointers)
    star = CATextLayer.layer()
    star.setString_(nsstr("★"))
    star.setFontSize_(200.0)
    star.setAlignmentMode_(nsstr("center"))
    star.setForegroundColor_(cgcolor(1.0, 0.84, 0.0, 1.0))
    star.setShadowColor_(cgcolor(1.0, 0.8, 0.1, 1.0))
    star.setShadowRadius_(18.0)
    star.setShadowOpacity_(0.9)

    star.setValue_forKeyPath_(NSNumber.numberWithDouble_(240.0), nsstr("bounds.size.width"))
    star.setValue_forKeyPath_(NSNumber.numberWithDouble_(240.0), nsstr("bounds.size.height"))
    star.setValue_forKeyPath_(NSNumber.numberWithDouble_(200.0), nsstr("position.x"))
    star.setValue_forKeyPath_(NSNumber.numberWithDouble_(200.0), nsstr("position.y"))

    spin = CABasicAnimation.animationWithKeyPath_(nsstr("transform.rotation.z"))
    spin.setFromValue_(NSNumber.numberWithDouble_(0.0))
    spin.setToValue_(NSNumber.numberWithDouble_(2.0 * math.pi))
    spin.setDuration_(6.0)
    spin.setRepeatCount_(float("inf"))
    star.addAnimation_forKey_(spin, nsstr("spinAnimation"))

    view.layer.addSublayer_(star)

    window.layoutIfNeeded()
    window.center()
    window.makeKeyAndOrderFront_(None)
    app.activateIgnoringOtherApps_(True)
    app.run()


if __name__ == "__main__":
    main()
