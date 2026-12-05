"""Implemented by Federico Zocco
    Last update: 10 November 2026
    
Implementation and simulation of the flows of the 
linear network designed in [1] in the case of 
"reduce and replace".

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

### Without "reduce" and "replace":
# Masses of batches:
m1 = 5 # kg
m2 = 3 # kg
m3 = 1 # kg

# Final time:
t_f = 17*3600 # second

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




# Compute m4(t):
t_vector = range(0, t_f)
m4_vector = np.zeros(t_f)
entry_c4_batch1_was_counted = 0 # flag equal to either 0 or 1
exit_c4_batch1_was_counted = 0
entry_c4_batch2_was_counted = 0
exit_c4_batch2_was_counted = 0
entry_c4_batch3_was_counted = 0
exit_c4_batch3_was_counted = 0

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
        
    elif t >= t3_out_1_4 and entry_c4_batch3_was_counted == 0:
         m4_vector[t] = m4_vector[t-1] + m3
         entry_c4_batch3_was_counted = 1
        
    elif t >= t3_in_2_4 and exit_c4_batch3_was_counted == 0:
         m4_vector[t] = m4_vector[t-1] - m3
         exit_c4_batch3_was_counted = 1
    
    else:
        m4_vector[t] = m4_vector[t-1]



# Compute m5(t):
m5_vector = np.zeros(t_f)
entry_c5_batch1_was_counted = 0 
exit_c5_batch1_was_counted = 0
entry_c5_batch2_was_counted = 0
exit_c5_batch2_was_counted = 0
entry_c5_batch3_was_counted = 0
exit_c5_batch3_was_counted = 0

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
        
    elif t >= t3_out_2_5 and entry_c5_batch3_was_counted == 0:
        m5_vector[t] = m5_vector[t-1] + m3
        entry_c5_batch3_was_counted = 1
        
    elif t >= t3_in_3_5 and exit_c5_batch3_was_counted == 0:
        m5_vector[t] = m5_vector[t-1] - m3
        exit_c5_batch3_was_counted = 1
    
    else:
        m5_vector[t] = m5_vector[t-1]
    
        
    
theta_f_vector = m4_vector + m5_vector 




### With "reduce" and "replace":
# Compute \hat{m}^4(t):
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





# Compute \hat{m}^5(t):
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



### Plots:   
plt.figure(figsize=(10, 10))
plt.plot(t_vector, m4_vector, 'b-', label = r'$m^4_{1,2}(t)$', linewidth=6)
plt.plot(t_vector, m5_vector, 'k-', label = r'$m^5_{2,3}(t)$', linewidth=6)
#plt.plot(t_vector, theta_f_vector, 'r--', label = r'$\theta_f(t)$', linewidth=6)
plt.plot(t_vector, m4hat_vector, 'r--', label = r'$\hat{m}^4_{1,2}(t)$', linewidth=6)
plt.plot(t_vector, m5hat_vector, 'm--', label = r'$\hat{m}^5_{2,3}(t)$', linewidth=6)
#plt.plot(t_vector, thetahat_f_vector, 'r:', label = r'$\theta_f(t)$', linewidth=6)
plt.grid()
plt.legend(loc='best', prop={'size': 27})
plt.xlabel(r"Time, $t$ [s]", fontsize=35)
plt.ylabel(r"Flows [kg]", fontsize=35) 
plt.xticks(fontsize=40)
plt.yticks(fontsize=40)
plt.xlim(left=0)
plt.xticks([0, 20000, 40000, 60000])

 