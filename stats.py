import math
from helper import data
class PositionErrorDistribution:
    """Grouped frequency distribution of data."""

    def __init__(self,data):
            self.data = data
            self.max_value= max(data)
            self.min_value= min(data)
            self.number_bins = math.ceil(math.log2(len(data)))
            self.class_width = math.ceil(((self.max_value - self.min_value) / self.number_bins) * 100) / 100
            self.frequency_map ={}
            self.generate_frequency_map()

    def generate_frequency_map(self)->None: 
        for i in range(self.number_bins):
            lower_class_limit = round(i * self.class_width + self.min_value,2)
            upper_class_limit = round(lower_class_limit + self.class_width,2)
            if i == self.number_bins - 1:
                freq = sum(1 for v in self.data if lower_class_limit <= v <= upper_class_limit)
            else:
                freq = sum(1 for v in self.data if lower_class_limit <= v < upper_class_limit)
            self.frequency_map[(lower_class_limit, upper_class_limit)] = freq

    def freq_poly(self)->list:
        mid_points = [(lower + upper) / 2 for lower, upper in self.frequency_map]
        step = getattr(self, "class_width", mid_points[1] - mid_points[0] if len(mid_points) > 1 else 0.1)
        mid_points.insert(0,mid_points[0]-step)
        mid_points.append(mid_points[-1]+step)
        frequencies = list(self.frequency_map.values())
        frequencies.insert(0,0)
        frequencies.append(0)

        return mid_points,frequencies

    def less_than_cumulative_frequency_curve_data(self,table: bool) ->tuple:
        imaginary_class_upper_limit = next(iter(self.frequency_map))[0]
        if table:
            return imaginary_class_upper_limit
        
        upper_class_limits = []
        upper_class_limits.append(imaginary_class_upper_limit)
        cumulutive_frequency = [0]

        c_f =0
        for interval,frequency in self.frequency_map.items():
            lower,upper = interval
            c_f+=frequency
            cumulutive_frequency.append(c_f)
            upper_class_limits.append(upper)

        return upper_class_limits,cumulutive_frequency

    def quartiles(self):
        N = len(self.data)
        q1_pos =  N/ 4
        median_pos = N / 2
        q3_pos = 3 * N / 4
        return q1_pos,median_pos,q3_pos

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

