from matplotlib import pyplot as plt
import math

def quiz1():
    capacitance = 1e-6
    resistor = 100

    x = [i * 0.00001 for i in range(0,300) ]
    y = []
    frequency = 1000
    amplitude = 10e-3

    def omega(f=frequency):
        return math.pi *2*f

    vout_y = []
    vout_y_n = []

    for val in x:
        v = math.sin(omega() * val) * amplitude
        y.append(v)

    for val in x:
        v  = resistor * capacitance * amplitude* omega() * math.cos(omega()*val)
        vout_y.append(v)


    for val in x:
        v  = -1 * resistor * capacitance * amplitude* omega() * math.cos(omega()*val)
        vout_y_n.append(v)


    plt.plot(x, y,color='red')
    plt.plot(x, vout_y,color='blue')
    plt.plot(x, vout_y_n,color='green')

    plt.title("1000 Hz Sine Wave")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()

def quiz2():
    dc_offset= -14.5
    amplitude = -10
    frequency = 1000


    x = [i*(math.pi)/2 for i in range(5)]
    x = [i * 0.00001 for i in range(0,300) ]


    y=[]


    def sin(wt):
        return math.sin(2 * math.pi *wt * frequency)

    for val in x:
        v = (-1* amplitude * sin(val)) + dc_offset
        y.append(v)

    plt.plot(x,y,color='red')
    plt.plot([0,x[-1]],[dc_offset,dc_offset],color='blue')
    plt.xlabel('radian')
    plt.ylabel('amplitude')
    plt.show()

quiz2()
    
