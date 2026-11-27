import matplotlib.pyplot as plt
from matplotlib.widgets import Button
from matplotlib.transforms import ScaledTranslation
import math
import numpy as np

def get_tally(frequency):
    groups = frequency // 5
    remainder = frequency % 5

    tally = " ".join(["||||̸"] * groups)

    if remainder > 0:
        tally += " " + "|" * remainder

    return tally.strip()

data = [
    0.12, 0.15, 0.18, 0.20, 0.22, 0.24, 0.25, 0.27, 0.29, 0.30,
    0.31, 0.33, 0.34, 0.36, 0.38, 0.39, 0.41, 0.42, 0.44, 0.45,
    0.46, 0.48, 0.49, 0.51, 0.53, 0.54, 0.56, 0.58, 0.60, 0.62,
    0.64, 0.66, 0.68, 0.71, 0.74, 0.78, 0.82, 0.88, 0.95, 1.10
]

class Position_errors:
    def __init__(self,pos_errors):
        self.position_errors=pos_errors

        #determine the range
        self.max_error = max(self.position_errors)
        self.min_error = min(self.position_errors)

        #determine range
        self.error_range = self.max_error-self.min_error
        
        #calculate the number of bins
        self.no_bins = math.ceil(math.log2(len(self.position_errors)))

        
        #calculate class width
        self.class_width = math.ceil(((self.max_error - self.min_error) / self.no_bins) * 100) / 100

        #frequency distribution
        self.frequency_map = {}
        self.generate_frequency_map()

    def generate_frequency_map(self):
        for i in range(self.no_bins):
            lower_class_limit = round(i * self.class_width + self.min_error,2)
            upper_class_limit = round(lower_class_limit + self.class_width,2)
            if i == self.no_bins - 1:
                freq = sum(1 for v in self.position_errors if lower_class_limit <= v <= upper_class_limit)
            else:
                freq = sum(1 for v in self.position_errors if lower_class_limit <= v < upper_class_limit)
            self.frequency_map[(lower_class_limit, upper_class_limit)] = freq

    def grouped_frequency_distribution(self):

        
        #visualize the frequency distribution
        fig,ax = plt.subplots(figsize=(6,3),dpi=150)

        #hide axis
        ax.axis('off')

        #define columns
        columns = ["Class Interval","Tally" ,"Frequency"]
        

        #prepare table rows
        rows = []
        for interval,frequency in self.frequency_map.items():
            lower,upper = interval
            tally = get_tally(frequency)
            rows.append([f"{lower:.2f} - {upper:.2f}",tally,frequency])
        rows.append(['Total','',sum(self.frequency_map.values())])

        # Draw the table
        table = ax.table(
            cellText=rows,
            colLabels=columns,
            loc="center",
            cellLoc="center",
            colWidths=[0.55,0.55, 0.35]
        )

        # Format the table
        table.auto_set_font_size(False)
        table.set_fontsize(12)
        table.scale(0.8, 1.8)

        # Style individual cells
        for (row, col), cell in table.get_celld().items():
        
            # Header formatting
            if row == 0:
                cell.set_facecolor("#264653")
                cell.set_text_props(color="white", weight="bold")
                cell.set_edgecolor("red")

            # Total row formatting
            elif row == len(rows):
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
        for row in range(0,self.no_bins+1):
            for col in range(len(columns)):
                table[(row, col)].get_text().set_fontsize(8)

        fig.canvas.draw()

        for row_idx in range(1, len(columns)):
            cell = table[self.no_bins + 1, row_idx]
            # (0.0, 0.0) to (1.0, 1.0) in the cell's own coordinates:
            # - 0.015 shifts slightly right of the left edge
            # - 0.07 and 0.91 trim the top and bottom end
            

            ax.plot([0.0, 0.0], [0.07, 0.92],
            color="#2A9D8F", linewidth=2.5,
            transform=cell.get_transform(), zorder=10, clip_on=False)
                    
  
        ax.set_title(
            "Frequency Distribution of Positioning Errors",
            fontsize=15,
            fontweight="bold",
            color="#264653",
            pad=25
        )

        plt.title("Frequency Distribution Table For the Position Errors")
        plt.show()

    def position_histogram(self):
        #draw a histogram
        fig,ax = plt.subplots(figsize=(4,3), dpi=150)

        bins = [key[0] for key in self.frequency_map]

        last_key = next(reversed(self.frequency_map))
        bins.append(last_key[1])

        ax.hist(self.position_errors,bins=bins,color='#3B82F6',edgecolor="#1E293B", linewidth=1.2)

        ax.set_xticks(bins)
        ax.set_xlabel("Absolute Position Error")
        ax.set_ylabel("Frequency")
        ax.set_title("Absolute Position Errors Histogram",fontsize=15,fontweight="bold",color="#264653",pad=25)
        ax.grid(axis="y", linestyle="--", alpha=0.5)


        fig.tight_layout()

        plt.show()

    def frequency_polygon(self):
        mid_points = [(lower + upper) / 2 for lower, upper in self.frequency_map]
        mid_points.insert(0,mid_points[0]-0.14)
        mid_points.append(mid_points[-1]+0.14)
        frequencies = list(self.frequency_map.values())
        frequencies.insert(0,0)
        frequencies.append(0)
        fig, ax = plt.subplots(figsize=(9, 5))
        modal_idx = frequencies.index(max(frequencies))
        modal_mid = mid_points[modal_idx]
        modal_freq = frequencies[modal_idx]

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
        # --- highlight modal point ---
        ax.plot(modal_mid, modal_freq, marker='o', markersize=12,
            color='red', zorder=5, label=f'Modal class ({modal_mid:.3f}, f={modal_freq})')


        ax.set_title(
            "Frequency Polygon of Robot Positioning Errors",
            fontsize=14,
            fontweight="bold",
            pad=15
        )

        ax.set_xlabel("Class Midpoints (mm)", fontsize=11)
        ax.set_ylabel("Frequency", fontsize=11)

        ax.grid(
            True,
            linestyle="--",
            alpha=0.4
        )

        ax.set_xticks(mid_points)
        ax.set_yticks(range(0, 13))

        plt.tight_layout()
        plt.show()

    def less_than_cumulative_frequency_curve(self):
       
        upper_class_limits = []
        cumulutive_frequency = [0]

        # Total frequency
        N = 40
        # Quartile positions
        q1_pos = N / 4
        median_pos = N / 2
        q3_pos = 3 * N / 4

        #define columns
        columns = ["Class","Freq" ,"Upper Boundary","C F"]
        rows = []
        imaginary_class_upper_limit = next(iter(self.frequency_map))[0]
        rows.append(["",0,imaginary_class_upper_limit,0])
        upper_class_limits.append(imaginary_class_upper_limit)
        c_f =0
        for interval,frequency in self.frequency_map.items():
            lower,upper = interval
            c_f+=frequency
            cumulutive_frequency.append(c_f)
            upper_class_limits.append(upper)
            rows.append([f"{lower:.2f} - {upper:.2f}",frequency,f"{upper:.2f}",c_f])

        fig, ax = plt.subplots(figsize=(7, 4.5), dpi=150)
        plt.subplots_adjust(bottom=0.1)  # Reserve space at the bottom for buttons

        state = {"view": 0}  # 0 = Table, 1 = Ogive Curve

        def render_view():
            ax.clear()

            if state['view'] == 0:
                ax.axis('off')

                table = ax.table(
                            cellText=rows,
                            colLabels=columns,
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
            else:
                ax.axis("on")
                        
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

                
                # Titles and labels
                ax.set_title(
                    'Less-than Cumulative Frequency Ogive\n'
                    'Distribution of Positioning Errors',
                    fontsize=15,
                    fontweight='bold',
                    pad=5
                )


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
                        cumulutive_frequency,
                        upper_class_limits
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


                ax.set_xlabel('Positioning Error (units)', fontsize=12)
                ax.set_ylabel('Cumulative Frequency', fontsize=12)
                ax.grid(True, linestyle="--", alpha=0.5)
                ax.legend()

            # Layout
            fig.canvas.draw_idle()
        def switch_view(step):
            state["view"] = (state["view"] + step) % 2
            render_view()

        # Add Prev / Next buttons at the bottom right
        ax_prev = plt.axes([0.68, 0.04, 0.1, 0.065])
        ax_next = plt.axes([0.80, 0.04, 0.1, 0.065])
        btn_prev = Button(ax_prev, "Prev")
        btn_next = Button(ax_next, "Next")

        btn_prev.on_clicked(lambda event: switch_view(-1))
        btn_next.on_clicked(lambda event: switch_view(1))

        # Also allow Left / Right arrow keys to switch views
        fig.canvas.mpl_connect(
            "key_press_event",
            lambda e: switch_view(1) if e.key == "right" else (switch_view(-1) if e.key == "left" else None),
        )
        plt.subplots_adjust(
            left=0.12,    # Space on the left for the Y-axis label and ticks
            right=0.95,   # How far right the plot box stretches (closer to 1 = wider)
            top=0.85,     # How high up the plot box stretches (leave room for title)
            bottom=0.22   # Space at the bottom for X-axis label and your Prev/Next buttons
        )

        render_view()
        plt.show()

Robot = Position_errors(data)
def what(w):
    if w == 1:
        Robot.grouped_frequency_distribution()
    if w==2:
        Robot.position_histogram()
    if w==3:
        Robot.frequency_polygon()
    if w==4:
        Robot.less_than_cumulative_frequency_curve()


what(4)
