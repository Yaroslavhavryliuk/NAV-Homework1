import matplotlib.pyplot as plt

def build_plot(plot_data):
    point_nums = plot_data["line_num"]
    times = plot_data["time"]
    norths = plot_data["north"]
    easts = plot_data["east"]
    plt.plot(easts, norths, marker='o')
    plt.xlabel("East, м")
    plt.ylabel("North, м")
    plt.title("Траєкторія руху робота")
    plt.grid(True)
    plt.ylim(-5, 5)
    p_time = 0
    for i in range(len(times)):
        c_time = times[i]
        if (c_time - p_time) > 2:
            plt.annotate(
                str(""),
                (float('nan'), float('nan')),
                xytext=(5, 5),
                textcoords="offset points"
            )
        plt.annotate(
            str(times[i]),
            (easts[i], norths[i]),
            xytext=(5, 5),
            textcoords="offset points"
        )
        p_time = c_time
    plt.show()