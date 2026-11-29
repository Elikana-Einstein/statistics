import matplotlib.pyplot as plt
from matplotlib.widgets import Button
from matplotlib.animation import FuncAnimation

from views import Plots
from helper import data
from stats import PositionErrorDistribution
from animations import Animations

class Position_errors:
    def __init__(self,data,plots,stats,anime):
        self.data = data
        self.stats = stats(self.data)
        self.anim = anime()
        self.display = plots(self.data,self.anim)


    def draw(self):
        state = {"index": 0,"anim":None}
        fig,ax = plt.subplots(figsize=(7,4.2),dpi=150)

        views = [
            lambda: self.display.show_welcome_view(ax, fig,data=self.stats.create_animated_name, name="Albert Einstein"),
            lambda: self.display.show_data_table(ax=ax),
            lambda: self.display.show_grouped_frequency_distribution(ax,fig, self.stats.frequency_map),
            lambda: self.display.show_position_histogram(ax, self.stats.boundaries),
            lambda: self.display.show_frequency_polygon(ax, self.stats.freq_poly),
            lambda: self.display.show_cumulative_frequency_table(ax,self.stats.frequency_map, self.stats.less_than_cumulative_frequency_curve_data,self.stats.boundaries),
            lambda: self.display.show_ogive(ax, self.stats.less_than_cumulative_frequency_curve_data,self.stats.quartiles),

        ]
        num_views = len(views)

        def display():
            # 1. Stop and release any previous animation(s) before clearing the axes
            self.anim._stop_animations(state.get("anim"))
            state["anim"] = None

            ax.clear()
            
            result = views[state["index"]]()
            # If the view returned a FuncAnimation, keep a reference so it doesn't get garbage-collected
            if isinstance(result, (FuncAnimation,list,tuple)):
                state["anim"] = result
            fig.canvas.draw_idle()

        def next_bin(event):
            state["index"] = (state["index"] + 1) % num_views
            display()
            

        def prev_bin(event):
            state["index"] = (state["index"] - 1) % num_views
            display()

        display()
        # Place Prev and Next buttons in the figure
        ax_prev = plt.axes([0.35, 0.04, 0.12, 0.06])
        ax_next = plt.axes([0.53, 0.04, 0.12, 0.06])
        btn_prev = Button(ax_prev, "Previous")
        btn_next = Button(ax_next, "Next")
        btn_prev.on_clicked(prev_bin)
        btn_next.on_clicked(next_bin)
        fig.subplots_adjust(left=0.12, right=0.95, top=0.84, bottom=0.26)
        plt.show()
       



        
               

Robot = Position_errors(data,Plots,PositionErrorDistribution,Animations)
Robot.draw()

