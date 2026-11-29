

data = [
    0.12, 0.15, 0.18, 0.20, 0.22, 0.24, 0.25, 0.27, 0.29, 0.30,
    0.31, 0.33, 0.34, 0.36, 0.38, 0.39, 0.41, 0.42, 0.44, 0.45,
    0.46, 0.48, 0.49, 0.51, 0.53, 0.54, 0.56, 0.58, 0.60, 0.62,
    0.64, 0.66, 0.68, 0.71, 0.74, 0.78, 0.82, 0.88, 0.95, 1.10
]



def get_tally(frequency):
    groups = frequency // 5
    remainder = frequency % 5

    tally = " ".join(["||||̸"] * groups)

    if remainder > 0:
        tally += " " + "|" * remainder

    return tally.strip()

def get_cell_order(row,col,mode: bool=True)->list:
    order=[]
    if mode:
        for c in range(col):
            if c %2 == 0:
                row_order = range(row)


            else:
                 row_order = range(row-1,-1,-1)
            for r in row_order:
                order.append((r,c))
    else:
        pass

    return order


font = {
    "fontsize": 28,
    "fontweight": "bold",
    "color": "#1E293B",
    "family": "sans-serif",
    }