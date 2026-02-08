import numpy as np


def solar_degradation(
    years,
    base_degradation,
    radiation_coeff,
    altitude_km,
    initial_power=1.0,
):
    """
    Compute relative solar array power degradation over time.

    Parameters
    ----------
    years : int
        Number of years to simulate.
    base_degradation : float
        Constant yearly degradation fraction (e.g. 0.02 for 2%).
    radiation_coeff : float
        Scaling factor for altitude-dependent radiation degradation.
    altitude_km : float
        Orbital altitude in kilometers.
    initial_power : float
        Initial normalized power (default = 1.0).

    Returns
    -------
    time : ndarray
        Array of years.
    power : ndarray
        Relative power over time.
    """

    time = np.arange(0, years + 1)
    power = np.zeros_like(time, dtype=float)
    power[0] = initial_power

    # Simple altitude-dependent radiation term (normalized)
    radiation_term = radiation_coeff * (altitude_km / 1000.0)

    yearly_degradation = base_degradation + radiation_term

    for t in range(1, len(time)):
        power[t] = power[t - 1] * (1.0 - yearly_degradation)

    return time, power
