# Person matte via Apple Vision. Usage: python segment.py <in.jpg> <out_rgba.png> [out_mask.png]
import sys, Quartz, Vision, objc
from Foundation import NSURL
inp, out = sys.argv[1], sys.argv[2]; maskout = sys.argv[3] if len(sys.argv) > 3 else None
src = Quartz.CGImageSourceCreateWithURL(NSURL.fileURLWithPath_(inp), None); cg = Quartz.CGImageSourceCreateImageAtIndex(src, 0, None)
W, H = Quartz.CGImageGetWidth(cg), Quartz.CGImageGetHeight(cg)
req = Vision.VNGeneratePersonSegmentationRequest.alloc().initWithCompletionHandler_(None); req.setQualityLevel_(Vision.VNGeneratePersonSegmentationRequestQualityLevelAccurate); req.setOutputPixelFormat_(Quartz.kCVPixelFormatType_OneComponent8)
h = Vision.VNImageRequestHandler.alloc().initWithCGImage_options_(cg, None); ok, err = h.performRequests_error_([req], None)
pb = req.results()[0].pixelBuffer()
mask = Quartz.CIImage.imageWithCVPixelBuffer_(pb); mw, mh = Quartz.CVPixelBufferGetWidth(pb), Quartz.CVPixelBufferGetHeight(pb)
mask = mask.imageByApplyingTransform_(Quartz.CGAffineTransformMakeScale(W/mw, H/mh))
base = Quartz.CIImage.imageWithCGImage_(cg)
f = Quartz.CIFilter.filterWithName_("CIBlendWithMask"); f.setValue_forKey_(base, "inputImage"); f.setValue_forKey_(Quartz.CIImage.emptyImage(), "inputBackgroundImage"); f.setValue_forKey_(mask, "inputMaskImage")
ctx = Quartz.CIContext.contextWithOptions_(None)
def save(ci, path):
    cgo = ctx.createCGImage_fromRect_(ci, Quartz.CGRectMake(0, 0, W, H)); dest = Quartz.CGImageDestinationCreateWithURL(NSURL.fileURLWithPath_(path), "public.png", 1, None); Quartz.CGImageDestinationAddImage(dest, cgo, None); Quartz.CGImageDestinationFinalize(dest)
save(f.outputImage(), out)
if maskout: save(mask, maskout)
print("ok", W, H)
