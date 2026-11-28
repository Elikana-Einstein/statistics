import matplotlib.pyplot as plt
import math
from helper import get_tally
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.animation import FuncAnimation


import numpy as np

class Plots:
    def __init__(self,data):
        self.data = data

    def show_data_table(self,ax: Axes,cols: int=8) ->None:
        if not self.data:
            print("No data available to display.")
            return
        # 1. Reshape 1D self.data into a 2D grid with  columns
        rows = math.ceil(len(self.data) / cols)
        table_data = []
        for r in range(rows):
            row_slice = [f"{val:.2f}" for val in self.data[r * cols : (r + 1) * cols]]
            # Pad the final row with empty strings so every row has `cols` cells
            row_slice.extend([""] * (cols - len(row_slice)))
            table_data.append(row_slice)

        
        ax.axis("off")  # Hide standard x/y plot axes

        # 3. Render the Matplotlib table
        table = ax.table(
            cellText=table_data,
            rowLabels=None,
            colLabels=None,
            loc="center",
            cellLoc="center",
        )
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1.0, 1.5)
        for (row, col), cell in table.get_celld().items():
            if col % 2 == 0:
                cell.set_facecolor("#9096EB")
                cell.set_edgecolor("#9096EB")

            else:
                cell.set_facecolor("#A3D6F0")
            
                cell.set_edgecolor("#A3D6F0")

        ax.set_title(
            f"{type(self).__name__} Data Table (n={len(self.data)})",
            pad=16,
            fontsize=12,
            weight="bold",
        )

    def show_grouped_frequency_distribution(self,ax: Axes,fig,frequency_map: dict):
        #visualize the frequency distribution

        #hide axis
        ax.axis('off')

        #define columns
        col_labels = ["Class Interval","Tally" ,"Frequency"]
        table_data=[]
        for interval,frequency in frequency_map.items():
            lower,upper = interval
            tally = get_tally(frequency)
            table_data.append([f"{lower:.2f} - {upper:.2f}",tally,frequency])
        table_data.append(['Total','',sum(frequency_map.values())])
        ax.axis("off")  # Hide standard x/y plot axes

        # 3. Render the Matplotlib table
        table = ax.table(
            cellText=table_data,
            colLabels=col_labels,
            loc="center",
            cellLoc="center",
        )
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1.0, 1.5)

        # Style individual cells
        for (row, col), cell in table.get_celld().items():
            # Header formatting
            if row == 0:
                cell.set_facecolor("#264653")
                cell.set_text_props(color="white", weight="bold")
                cell.set_edgecolor("red")

            # Total row formatting
            elif row == len(table_data):
                cell.set_facecolor("#2A9D8F")
                cell.set_text_props(color="white", weight="bold")
                cell.set_edgecolor("red")

            # Alternating row colours
            else:
                if row % 2 == 0:
                    cell.set_facecolor("#EAF4F4")
                else:
                    cell.set_facecolor("#F7F9FA")

                cell.set_edgecolor("#B7C9CC")
                cell.set_text_props(color="#264653")

            # Border thickness
        cell.set_linewidth(1.2)
        #changing fontsize of middle cells
        for row in range(0,len(table_data)+1):
            for col in range(len(col_labels)):
                table[(row, col)].get_text().set_fontsize(8)

        fig.canvas.draw()

        for row_idx in range(1, len(col_labels)):
            cell = table[len(table_data) , row_idx]
            ax.plot([0.0, 0.0], [0.07, 0.92],
            color="#2A9D8F", linewidth=2.5,
            transform=cell.get_transform(), zorder=10, clip_on=False)
                            

        ax.set_title(
            f"{type(self).__name__} Data Table (n={len(self.data)})",
            pad=16,
            fontsize=12,
            weight="bold",
        )

    def show_position_histogram(self,ax: Axes,class_boundaries: list) ->None:
        if not class_boundaries:
            ax.text(0.5, 0.5, "No boundaries data available", ha="center", va="center")
            return
        bins  = [float(b[0]) for b in class_boundaries] + [float(class_boundaries[-1][1])]
        ax.hist(self.data,bins=bins,color='#3B82F6',edgecolor="#1E293B", linewidth=1.2)

        ax.set_xticks(bins)
        ax.set_xlabel("Absolute Position Error (mm)")
        ax.set_ylabel("Frequency")
        ax.set_title("Absolute Position Errors Histogram",fontsize=15,fontweight="bold",color="#264653",pad=12)
        ax.grid(axis="y", linestyle="--", alpha=0.5)

    def show_frequency_polygon(self,ax,freq_poly):
        mid_points,frequencies = freq_poly()
        
        
        ax.plot(
            mid_points,
            frequencies,
            color="#264653",
            marker="o",
            markerfacecolor="#E76F51",
            markeredgecolor="#264653",
            linewidth=2.5,
            markersize=8
        )
        ax.set_title(
            "Frequency Polygon of Robot Positioning Errors",
            fontsize=14,
            fontweight="bold",
            pad=15
        )
        
        ax.set_xlabel("Class Midpoints (mm)", fontsize=11)
        ax.set_ylabel("Frequency", fontsize=11)
        ax.set_xticks(mid_points)
        ax.set_yticks(range(0, max(frequencies)+1))

    def show_cumulative_frequency_table(self,ax,frequency_map,img_upper_c_limit,class_boundaries):
        table_data=[]
        imaginary_class_upper_limit = img_upper_c_limit(table=True)
        table_data.append(["",0,imaginary_class_upper_limit,0])
        c_f =0
        for interval,frequency in frequency_map.items():
            lower,upper = interval
            c_f+=frequency
            table_data.append([f"{lower:.2f} - {upper:.2f}",frequency,f"{upper:.2f}",c_f])
        i=1
        for lower,upper in class_boundaries:
            table_data[i][2]=upper
            i+=1


        col_lables = ["Class","Freq" ,"Upper Boundary","C F"]
        #hide axis
        ax.axis('off')

        table = ax.table(
        cellText=table_data,
        colLabels=col_lables,
        loc="center",
        cellLoc="center",
        colWidths=[0.4,0.25, 0.35,0.25]
                            )
        # Format the table
        
        table.auto_set_font_size(False)
        table.set_fontsize(12)
        table.scale(0.8, 1.8)
        ax.set_title(
            "Lesss than Cumulative Frequency Distribution",
            fontsize=15,
            fontweight="bold",
            color="#264653",
            pad=15
            )
        # Style individual cells
        for (row, col), cell in table.get_celld().items():
            # Header formatting
            if row == 0:
                cell.set_facecolor("#264653")
                cell.set_text_props(color="white", weight="bold")
                cell.set_edgecolor("red")
            else:
                if row % 2 == 0:
                    cell.set_facecolor("#EAF4F4")
                else:
                    cell.set_facecolor("#F7F9FA")
                cell.set_edgecolor("#B7C9CC")
                cell.set_text_props(color="#264653")
        # Border thickness
        cell.set_linewidth(1.2)
        ax.set_title(
            "Less-Than Cumulative Frequency Distribution\nPositioning Errors",
            fontsize=13,
            fontweight="bold",
            color="#264653",
            pad=5
        )

    def show_ogive(self,ax,ogive_data,quartiles_data):
        ax.axis("on")
        upper_class_limits,cumulutive_frequency = ogive_data(table=False)
        ax.plot(
            upper_class_limits,
            cumulutive_frequency,
            color='#2563EB',
            linewidth=2.8,
            marker='o',
            markersize=7,
            markerfacecolor='white',
            markeredgewidth=2,
            label='Less-than ogive'
        )

        q1_pos,median_pos,q3_pos = quartiles_data()
        # Quartile positions on the Y-axis
        quartiles = {
            'Q1': (q1_pos, '#16A34A'),
            'Q2': (median_pos, '#DC2626'),
            'Q3': (q3_pos, '#D97706')
        }

        for name, (y_value, color) in quartiles.items():
                        
                # Find the X coordinate where the ogive
                # intersects the quartile frequency
                x_value = np.interp(
                    y_value,
                    np.asarray(cumulutive_frequency, dtype=float),
                    np.asarray(upper_class_limits, dtype=float)
                )
                # Horizontal line: Y-axis to ogive
                ax.hlines(
                    y=y_value,
                    xmin=0,
                    xmax=x_value,
                    color=color,
                    linestyle='--',
                    linewidth=1.5
                )
                # Vertical line: Ogive to X-axis
                ax.vlines(
                    x=x_value,
                    ymin=0,
                    ymax=y_value,
                    color=color,
                    linestyle='--',
                    linewidth=1.5
                )
                # Mark the intersection on the ogive
                ax.scatter(
                    x_value,
                    y_value,
                    color=color,
                    s=65,
                    zorder=5
                )
                # Display the quartile value on X-axis
                ax.annotate(
                    f'{name} = {x_value:.2f}',
                    xy=(x_value, 0),
                    xytext=(0, -0.2),
                    textcoords='offset points',
                    ha='center',
                    va='bottom',
                    color=color,
                    fontsize=6,
                    fontweight='bold'
                )
        
        
        # Titles and labels
        ax.set_title(
            'Less-than Cumulative Frequency Ogive\n'
            'Distribution of Positioning Errors',
            fontsize=15,
            fontweight='bold',
            pad=5
        )
        ax.set_xticks(upper_class_limits)
        ax.set_xlabel('Positioning Error (units)', fontsize=12)
        ax.set_ylabel('Cumulative Frequency', fontsize=12)
        
        

    def show_welcome_animation(
        self,
        ax: Axes,
        fig: Figure,
        name: str = "Albert Einstein",
        subtitle: str = "Positioning Error Statistical Analysis",
        seed: int | None = None,
    ) -> FuncAnimation:

        if not name:
            raise ValueError("Name cannot be empty.")

        rng = np.random.default_rng(seed)

        # ---- Canvas setup ----
        ax.clear()
        ax.set_axis_off()
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)

        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()

        ax_width = ax.bbox.width

        if ax_width <= 0:
            raise ValueError("Axes width must be greater than zero.")

        font = {
            "fontsize": 28,
            "fontweight": "bold",
            "color": "#1E293B",
            "family": "sans-serif",
        }

        base_y = 0.56

        # ---- Measure character widths ----
        def measure_width(text):
            artist = ax.text(0, 0, text, **font)
            width = artist.get_window_extent(renderer).width / ax_width
            artist.remove()
            return width

        # Measure each character, including spaces.
        widths = np.array([
            measure_width(ch) for ch in name
        ])

        total_width = float(widths.sum())

        # Center the entire name.
        cursor = 0.5 - total_width / 2

        targets = []

        for width in widths:
            targets.append(cursor + width / 2)
            cursor += width

        # ---- Create animated letters ----
        letters = []
        starts = []
        delays = []
        spins = []

        for i, ch in enumerate(name):

            if ch == " ":
                continue

            side = int(rng.integers(4))
            r = rng.uniform(0.08, 0.92)

            positions = [
                (0.02, r),
                (0.98, r),
                (r, 0.97),
                (r, 0.03),
            ]

            sx, sy = positions[side]

            artist = ax.text(
                sx,
                sy,
                ch,
                ha="center",
                va="center",
                alpha=0,
                rotation=0,
                **font,
            )

            letters.append((artist, targets[i]))
            starts.append((sx, sy))

            delays.append(int(rng.integers(0, 20)))

            # Controlled rotation for a cleaner appearance.
            spins.append(rng.uniform(-90, 90))

        # ---- Accent line ----
        (line,) = ax.plot(
            [],
            [],
            color="#3B82F6",
            linewidth=2.5,
            solid_capstyle="round",
        )

        # ---- Subtitle ----
        sub_text = ax.text(
            0.5,
            0.38,
            subtitle,
            ha="center",
            va="center",
            fontsize=11,
            color="#64748B",
            alpha=0,
        )

        # ---- Animation timing ----
        fly_frames = 75
        line_frames = 25
        fade_frames = 25
        bounce_height = 0.035
        bounce_duration = 12

        t_line = max(delays) + fly_frames

        total_frames = (
            t_line + line_frames + fade_frames
        )

        # ---- Smooth easing ----
        def ease(t):
            return t * t * (3 - 2 * t)

        artists = (
            [artist for artist, _ in letters]
            + [line, sub_text]
        )

        # ---- Initialization ----
        def init():

            for artist, _ in letters:
                artist.set_alpha(0)

            line.set_data([], [])
            sub_text.set_alpha(0)

            return artists

        # ---- Animation update ----
        def update(frame):

            # Animate letters.
            for (
                (artist, target_x),
                (sx, sy),
                delay,
                spin,
            ) in zip(letters, starts, delays, spins):

                progress = np.clip(
                    (frame - delay) / fly_frames,
                    0,
                    1,
                )

                eased = ease(progress)

                x = sx + (target_x - sx) * eased
                y = sy + (base_y - sy) * eased

                artist.set_position((x, y))

                artist.set_rotation(
                    spin * (1 - eased)
                )

                # Smooth fade-in.
                artist.set_alpha(
                    float(np.clip(progress * 4, 0, 1))
                )

            # Grow accent line.
            line_progress = np.clip(
                (frame - t_line) / line_frames,
                0,
                1,
            )

            half_width = 0.28 * ease(line_progress)

            line.set_data(
                [0.5 - half_width, 0.5 + half_width],
                [0.46, 0.46],
            )

            # Fade in subtitle.
            fade_progress = np.clip(
                (frame - t_line - line_frames) / fade_frames,
                0,
                1,
            )

            sub_text.set_alpha(float(fade_progress))

            return artists

        # ---- Return animation ----
        return FuncAnimation(
            fig,
            update,
            frames=total_frames,
            init_func=init,
            interval=30,
            repeat=False,
            blit=False,
            cache_frame_data=False,
        )
