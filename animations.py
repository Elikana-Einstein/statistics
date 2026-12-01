
from helper import get_cell_order
from matplotlib.animation import FuncAnimation
from matplotlib.figure import Figure
from matplotlib.axes import Axes
import numpy as np

class Animations:
    def __init__(self):
        pass

    def _stop_animations(self,anims):
        if anims is None:
            return
        if isinstance(anims, FuncAnimation):
            anims = [anims]
        for anim in anims:
            if isinstance(anim, FuncAnimation) and anim.event_source is not None:
                anim.event_source.stop()

    def table_animations(self,table,ax,rows,cols):
        cell_order = get_cell_order(rows,cols)

        # Animation settings
        frames_per_cell = 2
        artists = [cell.get_text() for cell in table.get_celld().values()]

        def init():
            for artist in artists:
                artist.set_alpha(0)
            return artists
            
        # Animation update
        def update(frame):
            cell_index = frame//frames_per_cell

            for i in range(min(cell_index,len(cell_order))):
                row,col = cell_order[i]
                table[(row,col)].get_text().set_alpha(1)

            if cell_index > 38:
                row,col = cell_order[-1]
                table[(row,col)].get_text().set_alpha(1)

                

            #reveal the current cell
            if cell_index < len(cell_order):
                row,col = cell_order[cell_index]
                progress = (frame % frames_per_cell)/frames_per_cell
                table[(row,col)].get_text().set_alpha(progress)
            return artists
        #create animation
        total_frames = (len(cell_order)+1)*frames_per_cell 
        animation = FuncAnimation(
            ax.figure,
            update,
            frames=total_frames,
            init_func=init,
            interval=30,
            repeat=False,
            blit=False,
            cache_frame_data=False,
            )
        return animation
    def grouped_frequency_distribution_animation(self,table,ax,rows,cols):

        # Animation settings
        frames_per_row = 4
        artists = [cell.get_text() for cell in table.get_celld().values()]

        def init():
            for artist in artists[cols:rows*cols-cols]:
                artist.set_alpha(0)
            return artists

        def update(frame):
            row_index = (frame//frames_per_row)+1

            for i in range(min(row_index,rows)):
                for c in range(cols):
                    table[(i,c)].get_text().set_alpha(1)
            
            #reveal the current row
            if row_index < cols:
                progress = (frame % frames_per_row)/frames_per_row
                for c in range(cols):
                    table[(row_index,c)].get_text().set_alpha(progress)
                return artists
        total_frames = rows*frames_per_row
        animation = FuncAnimation(
            ax.figure,
            update,
            frames=total_frames,
            init_func=init,
            interval=30,
            repeat=False,
            blit=False,
            cache_frame_data=False,
        )
        return animation
        

    def cumulative_frequency_table_animation(self,table,ax,rows,cols):
        # Reveal the table one column at a time.
        frames_per_column = 8
        artists = [cell.get_text() for cell in table.get_celld().values()]

        def init():
            for artist in artists:
                artist.set_alpha(0)
            return artists

        def update(frame):
            column_index = frame  // frames_per_column

            # Restore completed columns, and remove glow from the previous one.
            for c in range(min(column_index, cols)):
                for r in range(rows+1):
                    text = table[(r, c)].get_text()
                    text.set_alpha(1)
                    text.set_fontweight("normal")

            # Reveal the current column while giving its text a slight glow.
            if column_index < cols:
                progress = (frame % frames_per_column) / frames_per_column
                for r in range(rows+1):
                    text = table[(r, column_index)].get_text()
                    text.set_alpha(progress)
                    text.set_fontweight("bold")
            else:
                for r in range(rows+1):
                    text = table[(r, cols-1)].get_text()
                    text.set_fontweight("normal")





            return artists

        total_frames = cols * frames_per_column + frames_per_column
        animation = FuncAnimation(
            ax.figure,
            update,
            frames=total_frames,
            init_func=init,
            interval=30,
            repeat=False,
            blit=False,
            cache_frame_data=False,
        )
        return animation

    
    def welcome_animation(self,fig,delays,letters: list[tuple],line,sub_text: str,starts,spins) -> FuncAnimation:

        #  Animation timing 
        fly_frames = 60
        line_frames = 25
        fade_frames = 25
        bounce_height = 0.035
        bounce_duration = 12

        t_line = max(delays) + fly_frames

        total_frames = (
            t_line + line_frames + fade_frames
        )
        base_y = 0.56


        #  Smooth easing 
        def ease(t):
            return t * t * (3 - 2 * t)

        artists = (
            [artist for artist, _ in letters]
            + [line, sub_text]
        )

        #  Initialization 
        def init():

            for artist, _ in letters:
                artist.set_alpha(0)

            line.set_data([], [])
            sub_text.set_alpha(0)

            return artists

        #  Animation update 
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

        #  Return animation 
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


    def histogram_animation(self,bins,fig,data,ax):

        def update(frame):

            n, beans, patches = ax.hist(data[:frame],bins=bins,color='#3B82F6',edgecolor="#1E293B", linewidth=1.2)
            ax.set_yticks(range(0,14))
            i=0
            for x in n:
                if x>0:
                    i+=1
            patches[max(0,i-1)].set_facecolor('red')
            if frame > len(data):
                patches[-1].set_facecolor('#3B82F6')

        total_frames = len(data)+2
        animation = FuncAnimation(
            fig,
            update,
            frames=total_frames,
            interval=200,
            repeat=False

        )
        return animation
        

    def polygon_animation(self,ax,fig,mid_points,frequencies,x_ticks):


        def  calculate_modalclass(mid_points=mid_points,frequencies=frequencies):
            max_freq = max(frequencies)
            modal_index = frequencies.index(max_freq)
            modal_class_midpoint = mid_points[modal_index]
            x,y = modal_class_midpoint,max_freq
            x1,y1,x2,y2 = x-(mid_points[1]-mid_points[0])/2,y+0.5,x+(mid_points[1]-mid_points[0])/2,y+0.5
            x3,y3,x4,y4= x-(mid_points[1]-mid_points[0])/2,0,x+(mid_points[1]-mid_points[0])/2,0
            return (x1,y1,x2,y2),(x3,y3,x4,y4)

        def calculate_line_segments(x1, y1, x2, y2):

            segmentsx = []
            segmentsy = []

            gap = 0.4
            dash_length = 0.8

            if y1 == y2:
                length = abs(x2 - x1)
                num_segments = max(1, int(length / (dash_length + gap)))

                for i in range(num_segments):
                
                    x_start = x1 + (x2 - x1) * i / num_segments
                    x_end = x1 + (x2 - x1) * (i + 1) / num_segments

                    # Leave a gap at the end
                    x_end -= (1 if x2 > x1 else -1) * gap

                    segmentsx.extend([x_start, x_end,None])
                    segmentsy.extend([y1, y1,None])

            else:
                length = abs(y2 - y1)
                num_segments = max(1, int(length / (dash_length + gap)))

                for i in range(num_segments):
                
                    y_start = y1 + (y2 - y1) * i / num_segments
                    y_end = y1 + (y2 - y1) * (i + 1) / num_segments

                    # Leave a gap at the end
                    y_end -= (1 if y2 > y1 else -1) * gap

                    segmentsx.extend([x1, x1,None])
                    segmentsy.extend([y_start, y_end,None])

            return segmentsx, segmentsy


        def draw():
            subline1 = []
            subline2 = []
            x1,y1,x2,y2 = calculate_modalclass()[0]
            x3,y3,x4,y4 = calculate_modalclass()[1]
            segmentsx1,segmentsy1 = calculate_line_segments(x1,y1,x3,y3)
            segmentsx2,segmentsy2 = calculate_line_segments(x2,y2,x4,y4)

            for i in range(len(segmentsx1)-1):
                line1, = ax.plot([segmentsx1[i],segmentsx1[i+1]],[segmentsy1[i],segmentsy1[i+1]],color='green',linewidth=1.5)
                line2, = ax.plot([segmentsx2[i],segmentsx2[i+1]],[segmentsy2[i],segmentsy2[i+1]],color='green',linewidth=1.5)
                subline2.append(line2)
                subline1.append(line1)
            return subline1,subline2

            #ax.plot(segmentsx1, segmentsy1, color='green', linewidth=1.5)
            #ax.plot(segmentsx2, segmentsy2, color='green', linewidth=1.5)

    
        

        def update(frame):
            
            if frame <= len(mid_points):
                ax.scatter(mid_points[:frame], frequencies[:frame], color='red', s=50)
                ax.set_ylim(bottom=-0.5,top=0.5+max(frequencies))
            elif frame <= len(mid_points)*2:
                ax.plot(mid_points[:frame-len(mid_points)], frequencies[:frame-len(mid_points)], color="#264653", marker="o", markerfacecolor="#E76F51", markeredgecolor="#264653", linewidth=2.5, markersize=8)

            else:
                l1,l2=draw()

                l1[0].set_alpha(0)
                l2[0].set_alpha(0)
                l1[3].set_color('red')

            ax.set_yticks(range(0, max(frequencies)+1))
            ax.set_xticks(x_ticks)

        total_frames = (len(mid_points) * 2) + 10

        animation = FuncAnimation(
            fig,
            update,
            frames=total_frames + 1,
            interval=200,
            repeat=False,
            blit=False
        )
        return animation

