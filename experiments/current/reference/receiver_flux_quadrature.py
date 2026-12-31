"""The only interchangeable component in the receiver balance pilot."""

from scipy.integrate import cumulative_simpson, cumulative_trapezoid
from scipy.interpolate import CubicSpline, PchipInterpolator


METHODS = ("trapezoid", "simpson", "pchip", "cubic")


def integrate(method, t, flux):
    if method == "trapezoid":
        return cumulative_trapezoid(flux, x=t, axis=-1, initial=0)
    if method == "simpson":
        return cumulative_simpson(flux, x=t, axis=-1, initial=0)
    interpolator = {"pchip": PchipInterpolator, "cubic": CubicSpline}[method]
    primitive = interpolator(t, flux, axis=-1, extrapolate=False).antiderivative()
    return primitive(t) - primitive(t[0])[..., None]
