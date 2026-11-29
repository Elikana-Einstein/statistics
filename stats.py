import math
from helper import data
from decimal import Decimal
import numpy as np

class PositionErrorDistribution:
    """Grouped frequency distribution of data."""

    def __init__(self,data):
            self.data = [Decimal(str(x)) for x in data]
            self.max_value= max(self.data)
            self.min_value= min(self.data)
            self.number_bins = self.calculate_k()
            self.range = self.max_value - self.min_value
            self.u = self.calculate_u()
            self.class_width = self.calculate_i()
            self.frequency_map ={}
            self.boundaries = []
            self.generate_frequency_map()

    def generate_frequency_map(self)->None: 
        for i in range(self.number_bins):
            lower_class_limit = i * self.class_width + self.min_value
            lower_class_boundary = lower_class_limit - self.u/2
            upper_class_limit = lower_class_limit + self.class_width-self.u
            upper_class_boundary = upper_class_limit + self.u/2
            freq = sum(1 for v in self.data if lower_class_limit <= v <= upper_class_limit)
            self.frequency_map[(lower_class_limit, upper_class_limit)] = freq
            self.boundaries.append((lower_class_boundary,upper_class_boundary))

    def freq_poly(self)->list:
        mid_points = [(lower + upper) / 2 for lower, upper in self.boundaries]
        step = getattr(self, "class_width", mid_points[1] - mid_points[0] if len(mid_points) > 1 else 0.1)
        mid_points.insert(0,mid_points[0]-step)
        mid_points.append(mid_points[-1]+step)
        frequencies = list(self.frequency_map.values())
        frequencies.insert(0,0)
        frequencies.append(0)

        return mid_points,frequencies

    def less_than_cumulative_frequency_curve_data(self,table: bool) ->tuple:
        imaginary_class_upper_limit = self.boundaries[0][0]
        if table:
            return imaginary_class_upper_limit
        
        upper_class_limits = []
        upper_class_limits.append(imaginary_class_upper_limit)
        cumulutive_frequency = [0]

        c_f =0
        for interval,frequency in self.frequency_map.items():
            c_f+=frequency
            cumulutive_frequency.append(c_f)
        for lower,upper in self.boundaries:
            upper_class_limits.append(upper)
        return upper_class_limits,cumulutive_frequency

    def quartiles(self):
        N = len(self.data)
        q1_pos =  N/ 4
        median_pos = N / 2
        q3_pos = 3 * N / 4
        return q1_pos,median_pos,q3_pos

    def calculate_u(self):
        max_dec = 0

        for value in self.data:
            s = format(value.normalize(), 'f')
            if '.' in s:
                max_dec = max(max_dec, len(s.split('.')[1]))
        u = Decimal(10) ** (-max_dec)
        return u

    def calculate_k(self):
        n=len(self.data)
        k = math.ceil(math.log2(n + 1))
        while 2**k <= n:
            k += 1
        return k
    
    def calculate_i(self):
        # Step 4: width i (round UP to nearest u)
        raw = self.range / self.number_bins
        i = (raw / self.u).to_integral_value(rounding='ROUND_CEILING') * self.u
        return i

    def calculate_ax_width(self,ax):
        return ax.bbox.width
    
    # Measure character widths 
    def measure_width(self,text,ax,renderer,font,ax_width):
        artist = ax.text(0, 0, text, **font)
        width = artist.get_window_extent(renderer).width / ax_width
        artist.remove()
        return width

    def create_animated_name(self,name,ax,renderer,font,seed: int=None):
        #Create animated letters 
        # Measure each character, including spaces.
        ax_width=self.calculate_ax_width(ax)
        widths = np.array([
            self.measure_width(ch,ax,renderer,font,ax_width) for ch in name
        ])
        total_width = float(widths.sum())
        # Center the entire name.
        cursor = 0.5 - total_width / 2
        targets = []
        for width in widths:
            targets.append(cursor + width / 2)
            cursor += width
        rng = np.random.default_rng(seed)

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
            artist = ax.text(sx,sy,ch,ha="center",va="center",alpha=0,rotation=0,**font,)
            letters.append((artist, targets[i]))
            starts.append((sx, sy))
            delays.append(int(rng.integers(0, 20)))
            # Controlled rotation for a cleaner appearance.
            spins.append(rng.uniform(-90, 90))

        return delays,letters,starts,spins
    
    def __str__(self) -> str:
        if not self.frequency_map:
            return f"{type(self).__name__} (empty — call generate_frequency_map() first)"

        lines = [
            f"{'Interval':<18} | {'Freq':>6} | {'Histogram'}",
            "-" * 42,
        ]
        for (low, high), freq in self.frequency_map.items():
            interval = f"[{low:.2f}, {high:.2f})"
            bar = "#" * freq
            lines.append(f"{interval:<18} | {freq:>6} | {bar}")

        return "\n".join(lines)

