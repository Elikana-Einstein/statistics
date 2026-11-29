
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

            #reveal the current cell
            if cell_index < len(cell_order):
                row,col = cell_order[cell_index]
                progress = (frame % frames_per_cell)/frames_per_cell
                table[(row,col)].get_text().set_alpha(progress)
            return artists
        #create animation
        total_frames = len(cell_order)*frames_per_cell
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



        

