import matplotlib.pyplot as plt
import math
from helper import get_tally,font
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.animation import FuncAnimation
import numpy as np
from stats import PositionErrorDistribution

class Plots(PositionErrorDistribution):
    def __init__(self,data,anime):
        self.data = data
        self.ani = anime

    def show_data_table(self,ax: Axes,cols: int = 8,title: str = "Dataset A: Robotic Arm Positioning Error (mm)") -> None:

        if not self.data:
            ax.clear()
            ax.axis("off")
            ax.text(
                0.5, 0.5,
                "No data available",
                ha="center",
                va="center",
                fontsize=12,
                color="#64748B",
            )
            return

        if cols < 1:
            raise ValueError("cols must be greater than zero.")

        ax.clear()
        ax.axis("off")

        data = np.asarray(self.data).ravel()

        rows = math.ceil(len(data) / cols)

        table_data = []

        for r in range(rows):
            row = [
                f"{val:.2f}"
                for val in data[r * cols:(r + 1) * cols]
            ]

            row.extend([""] * (cols - len(row)))
            table_data.append(row)

        table = ax.table(
            cellText=table_data,
            loc="center",
            cellLoc="center",
            bbox=[0.02, 0.05, 0.96, 0.85],
        )

        table.auto_set_font_size(False)
        table.set_fontsize(10)

        colors = ["#9096EB", "#A3D6F0"]

        for (row, col), cell in table.get_celld().items():

            cell.set_facecolor(colors[col % 2])
            cell.set_edgecolor("#FFFFFF")
            cell.set_linewidth(1.2)

            cell.set_text_props(
                color="#1E293B",
                fontsize=10,
                fontweight="medium",
            )

            cell.set_height(0.85 / rows)
            # Hide the value initially.
            cell.get_text().set_alpha(0)

        ax.set_title(
            title,
            pad=18,
            fontsize=13,
            fontweight="bold",
            color="#1E293B",
        )

        animation = self.ani.table_animations(table,ax,rows,cols)
        return animation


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
            if row == 0 or row == len(table_data):
                cell.get_text().set_alpha(1)
            else:
                cell.get_text().set_alpha(0)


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
            "grouped frequency distribution OF Dataset A",
            pad=16,
            fontsize=12,
            weight="bold",
        )
        animation = self.ani.grouped_frequency_distribution_animation(table,ax,len(table_data),len(col_labels))
        return animation


    def show_position_histogram(self,ax: Axes,class_boundaries: list,fig: Figure) ->None:
        if not class_boundaries:
            ax.text(0.5, 0.5, "No boundaries data available", ha="center", va="center")
            return
        bins  = [float(b[0]) for b in class_boundaries] + [float(class_boundaries[-1][1])]
        
        ax.set_xticks(bins)
        ax.set_yticks(range(0,14))

        ax.set_xlabel("Class Boundaries (mm)")
        ax.set_ylabel("Frequency")
        ax.set_title("Absolute Position Errors Histogram",fontsize=15,fontweight="bold",color="#264653",pad=12)
        ax.grid(axis="y", linestyle="--", alpha=0.5)
        animation = self.ani.histogram_animation(bins,fig,self.data,ax)
        return animation


    def show_frequency_polygon(self,ax,freq_poly,fig):
        mid_points,frequencies = freq_poly()
        
        
        
        ax.set_title(
            "Frequency Polygon of Robot Positioning Errors",
            fontsize=14,
            fontweight="bold",
            pad=15
        )
        x_ticks =[mid_points[0]- (mid_points[1] - mid_points[0])]+ mid_points + [mid_points[-1] + (mid_points[1] - mid_points[0])]

        animation = self.ani.polygon_animation(ax,fig,mid_points,frequencies,x_ticks)
        
        ax.set_xlabel("Class Midpoints (mm)", fontsize=11)
        ax.set_ylabel("Frequency", fontsize=11)
        ax.set_ylim(bottom=-0.5,top=0.5+max(frequencies))

        ax.set_xticks(x_ticks)
        ax.set_yticks(range(0, max(frequencies)+1))

        return animation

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
            cell.get_text().set_alpha(0)
        ax.set_title(
            "Less-Than Cumulative Frequency Distribution\nPositioning Errors",
            fontsize=13,
            fontweight="bold",
            color="#264653",
            pad=5
        )
        animation = self.ani.cumulative_frequency_table_animation(table,ax,len(table_data),len(col_lables))
        return animation
        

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
        ax.set_xlabel('Upper class boundaries (mm)', fontsize=12)
        ax.set_ylabel('Cumulative Frequency', fontsize=12)
        
    def show_welcome_view(self,ax,fig,data: tuple,name: str = "Albert Einstein",subtitle: str = 'Welcome back',seed: int | None = None):
        # Canvas setup 
        ax.clear()
        ax.set_axis_off()
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)


        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()

        ax_width = self.calculate_ax_width(ax)

        if ax_width <= 0:
            raise ValueError("Axes width must be greater than zero.")
        
        
        
        delays,letters,starts,spins = data(name,ax,renderer,font)
        

        # Accent line
        (line,) = ax.plot([],[],color="#3B82F6",linewidth=2.5,solid_capstyle="round",)

        #Subtitle 
        sub_text = ax.text(0.5,0.38,subtitle,ha="center",va="center",fontsize=11,color="#64748B",alpha=0,)

        animation = self.ani.welcome_animation(fig,delays,letters,line,sub_text,starts,spins)
        return animation



        
        



