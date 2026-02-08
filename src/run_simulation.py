import matplotlib.pyplot as plt

from degradation_model import solar_degradation


def main():
    years = 10
    base_degradation = 0.02          # 2% per year
    radiation_coeff = 0.01           # altitude scaling factor

    altitudes = [400, 700]            # km

    plt.figure()

    for altitude in altitudes:
        time, power = solar_degradation(
            years=years,
            base_degradation=base_degradation,
            radiation_coeff=radiation_coeff,
            altitude_km=altitude,
        )

        plt.plot(time, power, label=f"{altitude} km")

    plt.xlabel("Time [years]")
    plt.ylabel("Relative Solar Array Power")
    plt.title("Solar Array Degradation in LEO")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("results/power_vs_time.png")
    plt.close()


if __name__ == "__main__":
    main()
