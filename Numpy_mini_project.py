#vibration analysis of a machine
import numpy as np
time=np.linspace(0,2,50)   #50 data points in 2 second

displacement=np.array([0.0, 0.02, 0.05, 0.09, 0.14, 0.20, 0.27, 0.35, 0.44, 0.52,
0.60, 0.67, 0.73, 0.78, 0.82, 0.85, 0.87, 0.88, 0.88, 0.87,
0.85, 0.82, 0.78, 0.73, 0.67, 0.60, 0.52, 0.44, 0.35, 0.27,
0.20, 0.14, 0.09, 0.05, 0.02, 0.00, -0.02, -0.05, -0.09, -0.14,
-0.20, -0.27, -0.35, -0.44, -0.52, -0.60, -0.67, -0.73, -0.78, -0.82])
#displacement in mm

velocity=(displacement[1: ]-displacement[ : -1])/(time[1: ]-time[ :-1])

accelaration=( velocity[1: ]-velocity[ : -1])/(time[2: ]-time[1:-1])

max_disp=np.max(np.abs(displacement)) #need to handle negative values

max_index=np.argmax(np.abs(displacement)) #need to handle negative values

time_of_max= time[max_index]         #time at which max displacement occured

abnormal_vibration= displacement[ np.abs(displacement) > 0.5 ] #filltering

mean_disp=np.mean(displacement)

std_disp=np.std(displacement)

normalized_disp= (displacement-np.min(displacement))/(np.max(displacement)-np.min(displacement))

print("the velocity: ",velocity, "mm/s")

print("the accelaration: ",np.round(accelaration,4), "mm/s^2")

print("the max displacement: ",max_disp)

print("the time of max displacement: ",time_of_max, "second")

print("the abnormal vibration: ",abnormal_vibration)

print("the mean displacement: ",mean_disp, "mm")

print("the standard deviation of displacement: ",std_disp)

print("the normalized displacement: ",np.round(normalized_disp,3))
