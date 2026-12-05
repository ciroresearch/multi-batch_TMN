"""Implemented by Federico Zocco
    Last update: 10 November 2026
    
Implementation and simulation of the flows of the 
network "N_rem" designed in [1].

References:
    [1] Zocco, F. and Malvezzi, M., 2026. Multi-batch 
    thermodynamical material networks: Principles,
    visualization, and circularity 
    designs. Preprint available on Research 
    Square: https://dx.doi.org/10.21203/rs.3.rs-11985511/v1.
    [2] Zocco, F., Sopasakis, P., Smyth, B. 
    and Haddad, W.M., 2023. Thermodynamical 
    material networks for modeling, planning, 
    and control of circular material flows. 
    International Journal of Sustainable Engineering, 
    16(1), pp. 1-14.
    [3] Zocco, F., 2026. Circularity of 
    thermodynamical material networks: Indicators, 
    examples, and algorithms. Circular Economy and 
    Sustainability, 6(2), p. 94.
    """

import numpy as np
import matplotlib.pyplot as plt

# Masses of batches:
m1 = 5 # kg
m2 = 3 # kg
m3 = 1 # kg

# Final time:
t_f = 25*3600 # second

# Times for c4_1_2:
T_t = 3600 # 1 hour     
t1_out_1_4 = 5
t1_in_2_4 = t1_out_1_4 + T_t
t2_out_1_4 = t1_out_1_4 + 3*3600  
t2_in_2_4 = t2_out_1_4 + T_t
t3_out_1_4 = t2_out_1_4 + 3*3600  
t3_in_2_4 = t3_out_1_4 + T_t


# Times for c5_2_3:     
t1_out_5_3 = t3_out_1_4 - 0.5*3600    
t1_out_2_5 = t1_out_5_3 - T_t   
t2_out_2_5 = t1_out_5_3 + 3*3600  
t2_in_3_5 = t2_out_2_5 + T_t
t3_out_2_5 = t2_in_3_5 + 3*3600 
t3_in_3_5 = t3_out_2_5 + T_t


# Times for c8_3_6:
t1_out_3_8 = t3_in_3_5 + 2*3600
t1_out_8_6 = t1_out_3_8 + T_t
t2_out_3_8 = t1_out_8_6 + 3600
t2_out_8_6 = t2_out_3_8 + T_t


# Times for c9_6_7:
t1_out_6_9 = t2_out_8_6 + 2*3600
t1_out_9_7 = t1_out_6_9 + T_t
t2_out_6_9 = t1_out_9_7 + 0.5*3600
t2_out_9_7 = t2_out_6_9 + T_t


t_vector = range(0, t_f)


 
### N_l with "reduce" and "replace":
# Compute \hat{m}^4_{1,2}(t):
m4hat_vector = np.zeros(t_f)
entry_c4_batch1_was_counted = 0 # flag equal to either 0 or 1
exit_c4_batch1_was_counted = 0
entry_c4_batch2_was_counted = 0
exit_c4_batch2_was_counted = 0

for t in t_vector: 
    if t >= t1_out_1_4 and entry_c4_batch1_was_counted == 0:
        m4hat_vector[t] = m4hat_vector[t-1] + m1
        entry_c4_batch1_was_counted = 1
        
    elif t >= t1_in_2_4 and exit_c4_batch1_was_counted == 0:
        m4hat_vector[t] = m4hat_vector[t-1] - m1
        exit_c4_batch1_was_counted = 1
    
    elif t >= t2_out_1_4 and entry_c4_batch2_was_counted == 0:
         m4hat_vector[t] = m4hat_vector[t-1] + m2
         entry_c4_batch2_was_counted = 1
    
    elif t >= t2_in_2_4 and exit_c4_batch2_was_counted == 0:
         m4hat_vector[t] = m4hat_vector[t-1] - m2
         exit_c4_batch2_was_counted = 1
    
    else:
        m4hat_vector[t] = m4hat_vector[t-1]


# Compute \hat{m}^5_{2,3}(t):
m5hat_vector = np.zeros(t_f)
entry_c5_batch1_was_counted = 0 
exit_c5_batch1_was_counted = 0
entry_c5_batch2_was_counted = 0
exit_c5_batch2_was_counted = 0

for t in t_vector:
    if t >= t1_out_2_5 and entry_c5_batch1_was_counted == 0:
        m5hat_vector[t] = m5hat_vector[t-1] + m1
        entry_c5_batch1_was_counted = 1
        
    elif t >= t1_out_5_3 and exit_c5_batch1_was_counted == 0:
        m5hat_vector[t] = m5hat_vector[t-1] - m1
        exit_c5_batch1_was_counted = 1
        
    elif t >= t2_out_2_5 and entry_c5_batch2_was_counted == 0:
        m5hat_vector[t] = m5hat_vector[t-1] + m2
        entry_c5_batch2_was_counted = 1
        
    elif t >= t2_in_3_5 and exit_c5_batch2_was_counted == 0:
        m5hat_vector[t] = m5hat_vector[t-1] - m2
        exit_c5_batch2_was_counted = 1
    
    else:
        m5hat_vector[t] = m5hat_vector[t-1]
        
        
thetahat_f_vector = m4hat_vector + m5hat_vector



### Net_rem:
# Compute m^4_{1,2}(t):
m4_vector = np.zeros(t_f)
entry_c4_batch1_was_counted = 0 # flag equal to either 0 or 1
exit_c4_batch1_was_counted = 0
entry_c4_batch2_was_counted = 0
exit_c4_batch2_was_counted = 0

for t in t_vector: 
    if t >= t1_out_1_4 and entry_c4_batch1_was_counted == 0:
        m4_vector[t] = m4_vector[t-1] + m1
        entry_c4_batch1_was_counted = 1
        
    elif t >= t1_in_2_4 and exit_c4_batch1_was_counted == 0:
        m4_vector[t] = m4_vector[t-1] - m1
        exit_c4_batch1_was_counted = 1
    
    elif t >= t2_out_1_4 and entry_c4_batch2_was_counted == 0:
         m4_vector[t] = m4_vector[t-1] + m2
         entry_c4_batch2_was_counted = 1
    
    elif t >= t2_in_2_4 and exit_c4_batch2_was_counted == 0:
         m4_vector[t] = m4_vector[t-1] - m2
         exit_c4_batch2_was_counted = 1
    
    else:
        m4_vector[t] = m4_vector[t-1]
        
        
# Compute m^5_{2,3}(t):
m5_vector = np.zeros(t_f)
entry_c5_batch1_was_counted = 0 
exit_c5_batch1_was_counted = 0
entry_c5_batch2_was_counted = 0
exit_c5_batch2_was_counted = 0

for t in t_vector:
    if t >= t1_out_2_5 and entry_c5_batch1_was_counted == 0:
        m5_vector[t] = m5_vector[t-1] + m1
        entry_c5_batch1_was_counted = 1
        
    elif t >= t1_out_5_3 and exit_c5_batch1_was_counted == 0:
        m5_vector[t] = m5_vector[t-1] - m1
        exit_c5_batch1_was_counted = 1
        
    elif t >= t2_out_2_5 and entry_c5_batch2_was_counted == 0:
        m5_vector[t] = m5_vector[t-1] + m2
        entry_c5_batch2_was_counted = 1
        
    elif t >= t2_in_3_5 and exit_c5_batch2_was_counted == 0:
        m5_vector[t] = m5_vector[t-1] - m2
        exit_c5_batch2_was_counted = 1
    
    else:
        m5_vector[t] = m5_vector[t-1]
        


# Compute m^8_{3,6}(t):
m8_vector = np.zeros(t_f)
entry_c8_batch1_was_counted = 0 
exit_c8_batch1_was_counted = 0
entry_c8_batch2_was_counted = 0
exit_c8_batch2_was_counted = 0

for t in t_vector:
    if t >= t1_out_3_8 and entry_c8_batch1_was_counted == 0:
        m8_vector[t] = m8_vector[t-1] + m1
        entry_c8_batch1_was_counted = 1
        
    elif t >= t1_out_8_6 and exit_c8_batch1_was_counted == 0:
        m8_vector[t] = m8_vector[t-1] - m1
        exit_c8_batch1_was_counted = 1
        
    elif t >= t2_out_3_8 and entry_c8_batch2_was_counted == 0:
        m8_vector[t] = m8_vector[t-1] + m2
        entry_c8_batch2_was_counted = 1
        
    elif t >= t2_out_8_6 and exit_c8_batch2_was_counted == 0:
        m8_vector[t] = m8_vector[t-1] - m2
        exit_c8_batch2_was_counted = 1
    
    else:
        m8_vector[t] = m8_vector[t-1]
        
        
        
# Compute m^9_{6,7}(t):
m9_vector = np.zeros(t_f)
entry_c9_batch1_was_counted = 0 
exit_c9_batch1_was_counted = 0
entry_c9_batch2_was_counted = 0
exit_c9_batch2_was_counted = 0

for t in t_vector:
    if t >= t1_out_6_9 and entry_c9_batch1_was_counted == 0:
        m9_vector[t] = m9_vector[t-1] + m1
        entry_c9_batch1_was_counted = 1
        
    elif t >= t1_out_9_7 and exit_c9_batch1_was_counted == 0:
        m9_vector[t] = m9_vector[t-1] - m1
        exit_c9_batch1_was_counted = 1
        
    elif t >= t2_out_6_9 and entry_c9_batch2_was_counted == 0:
        m9_vector[t] = m9_vector[t-1] + m2
        entry_c9_batch2_was_counted = 1
        
    elif t >= t2_out_9_7 and exit_c9_batch2_was_counted == 0:
        m9_vector[t] = m9_vector[t-1] - m2
        exit_c9_batch2_was_counted = 1
    
    else:
        m9_vector[t] = m9_vector[t-1]


theta_f_vector = m4_vector + m5_vector + m8_vector + m9_vector



### Plots:   
plt.figure(figsize=(10, 10))
plt.plot(t_vector, m4hat_vector, 'r-', label = r'$\hat{m}^4_{1,2}(t)$', linewidth=6)
plt.plot(t_vector, m5hat_vector, 'm-', label = r'$\hat{m}^5_{2,3}(t)$', linewidth=6)
#plt.plot(t_vector, thetahat_f_vector, 'b:', label = r'$\hat{\theta}_f(t)$', linewidth=6)
plt.plot(t_vector, m4_vector, 'b--', label = r'$m^4_{1,2}(t)$', linewidth=6)
plt.plot(t_vector, m5_vector, 'g--', label = r'$m^5_{2,3}(t)$', linewidth=6)
plt.plot(t_vector, m8_vector, 'y--', label = r'$m^8_{3,6}(t)$', linewidth=6)
plt.plot(t_vector, m9_vector, 'k--', label = r'$m^9_{6,7}(t)$', linewidth=6)
#plt.plot(t_vector, theta_f_vector, 'k:', label = r'$\theta_f(t)$', linewidth=6)
plt.grid()
plt.legend(loc='best', prop={'size': 27})
plt.xlabel(r"Time, $t$ [s]", fontsize=35)
plt.ylabel(r"Flows [kg]", fontsize=35) 
plt.xticks(fontsize=40)
plt.yticks(fontsize=40)
plt.xlim(left=0)
plt.xticks([0, 30000, 60000, 90000])

 