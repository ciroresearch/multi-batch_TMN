"""Implemented by Federico Zocco
    Last update: 10 November 2026
    
Implementation and simulation of the stocks of the 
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

# Initial conditions:
m1_0 = 10 # kg
m2_0 = 10 # kg
m3_0 = 10 # kg


# Compute m1(t):
t_vector = range(0, t_f)
m1_vector = np.zeros(t_f)
entry_c4_batch1_was_counted = 0 # flag egual to either 0 or 1
entry_c4_batch2_was_counted = 0
entry_c4_batch3_was_counted = 0

for t in t_vector: 
    if t == 0:
        m1_vector[t] = m1_0
    
    elif t >= t1_out_1_4 and entry_c4_batch1_was_counted == 0:
        m1_vector[t] = m1_vector[t-1] - m1
        entry_c4_batch1_was_counted = 1
    
    elif t >= t2_out_1_4 and entry_c4_batch2_was_counted == 0:
         m1_vector[t] = m1_vector[t-1] - m2
         entry_c4_batch2_was_counted = 1
        
    elif t >= t3_out_1_4 and entry_c4_batch3_was_counted == 0:
         m1_vector[t] = m1_vector[t-1] - m3
         entry_c4_batch3_was_counted = 1
    
    else:
        m1_vector[t] = m1_vector[t-1]



# Compute m2(t):
m2_vector = np.zeros(t_f)
exit_c4_batch1_was_counted = 0
exit_c4_batch2_was_counted = 0
exit_c4_batch3_was_counted = 0
entry_c5_batch1_was_counted = 0 
entry_c5_batch2_was_counted = 0
entry_c5_batch3_was_counted = 0

for t in t_vector:
    if t == 0:
        m2_vector[t] = m2_0
    
    elif t >= t1_in_2_4 and exit_c4_batch1_was_counted == 0:
        m2_vector[t] = m2_vector[t-1] + m1
        exit_c4_batch1_was_counted = 1
    
    elif t >= t2_in_2_4 and exit_c4_batch2_was_counted == 0:
         m2_vector[t] = m2_vector[t-1] + m2
         exit_c4_batch2_was_counted = 1
         
    elif t >= t3_in_2_4 and exit_c4_batch3_was_counted == 0:
         m2_vector[t] = m2_vector[t-1] + m3
         exit_c4_batch3_was_counted = 1
    
    elif t >= t1_out_2_5 and entry_c5_batch1_was_counted == 0:
        m2_vector[t] = m2_vector[t-1] - m1
        entry_c5_batch1_was_counted = 1
        
    elif t >= t2_out_2_5 and entry_c5_batch2_was_counted == 0:
        m2_vector[t] = m2_vector[t-1] - m2
        entry_c5_batch2_was_counted = 1
        
    elif t >= t3_out_2_5 and entry_c5_batch3_was_counted == 0:
        m2_vector[t] = m2_vector[t-1] - m3
        entry_c5_batch3_was_counted = 1
    
    else:
        m2_vector[t] = m2_vector[t-1]
    




# Compute m3(t):
m3_vector = np.zeros(t_f)
exit_c5_batch1_was_counted = 0
exit_c5_batch2_was_counted = 0
exit_c5_batch3_was_counted = 0

for t in t_vector: 
    if t == 0:
        m3_vector[t] = m3_0
    
    elif t >= t1_out_5_3 and exit_c5_batch1_was_counted == 0:
        m3_vector[t] = m3_vector[t-1] + m1
        exit_c5_batch1_was_counted = 1
        
    elif t >= t2_in_3_5 and exit_c5_batch2_was_counted == 0:
        m3_vector[t] = m3_vector[t-1] + m2
        exit_c5_batch2_was_counted = 1
    
    elif t >= t3_in_3_5 and exit_c5_batch3_was_counted == 0:
        m3_vector[t] = m3_vector[t-1] + m3
        exit_c5_batch3_was_counted = 1
        
    else:
        m3_vector[t] = m3_vector[t-1]
    
        
    
theta_s_vector = m1_vector + m2_vector + m3_vector 







### With "reduce" and "replace":

# Compute \hat{m}^1(t):
m1hat_vector = np.zeros(t_f)
entry_c4_batch1_was_counted = 0 # flag equal to either 0 or 1
entry_c4_batch2_was_counted = 0

for t in t_vector: 
    if t == 0:
        m1hat_vector[t] = m1_0
    
    elif t >= t1_out_1_4 and entry_c4_batch1_was_counted == 0:
        m1hat_vector[t] = m1hat_vector[t-1] - m1
        entry_c4_batch1_was_counted = 1
    
    elif t >= t2_out_1_4 and entry_c4_batch2_was_counted == 0:
         m1hat_vector[t] = m1hat_vector[t-1] - m2
         entry_c4_batch2_was_counted = 1
    
    else:
        m1hat_vector[t] = m1hat_vector[t-1]
        

# Compute \hat{m}^2(t):
m2hat_vector = np.zeros(t_f)
exit_c4_batch1_was_counted = 0
exit_c4_batch2_was_counted = 0
entry_c5_batch1_was_counted = 0 
entry_c5_batch2_was_counted = 0

for t in t_vector:
    if t == 0:
        m2hat_vector[t] = m2_0
    
    elif t >= t1_in_2_4 and exit_c4_batch1_was_counted == 0:
        m2hat_vector[t] = m2hat_vector[t-1] + m1
        exit_c4_batch1_was_counted = 1
    
    elif t >= t2_in_2_4 and exit_c4_batch2_was_counted == 0:
         m2hat_vector[t] = m2hat_vector[t-1] + m2
         exit_c4_batch2_was_counted = 1
    
    elif t >= t1_out_2_5 and entry_c5_batch1_was_counted == 0:
        m2hat_vector[t] = m2hat_vector[t-1] - m1
        entry_c5_batch1_was_counted = 1
        
    elif t >= t2_out_2_5 and entry_c5_batch2_was_counted == 0:
        m2hat_vector[t] = m2hat_vector[t-1] - m2
        entry_c5_batch2_was_counted = 1
    
    else:
        m2hat_vector[t] = m2hat_vector[t-1]




# Compute \hat{m}^3(t):
m3hat_vector = np.zeros(t_f)
exit_c5_batch1_was_counted = 0
exit_c5_batch2_was_counted = 0

for t in t_vector: 
    if t == 0:
        m3hat_vector[t] = m3_0
    
    elif t >= t1_out_5_3 and exit_c5_batch1_was_counted == 0:
        m3hat_vector[t] = m3hat_vector[t-1] + m1
        exit_c5_batch1_was_counted = 1
        
    elif t >= t2_in_3_5 and exit_c5_batch2_was_counted == 0:
        m3hat_vector[t] = m3hat_vector[t-1] + m2
        exit_c5_batch2_was_counted = 1
        
    else:
        m3hat_vector[t] = m3hat_vector[t-1]
    
        
    
thetahat_s_vector = m1hat_vector + m2hat_vector + m3hat_vector




### Plots:   
plt.figure(figsize=(10, 10))
plt.plot(t_vector, m1_vector, 'b-', label = r'$m_1(t)$', linewidth=6)
plt.plot(t_vector, m2_vector, 'k-', label = r'$m_2(t)$', linewidth=6)
plt.plot(t_vector, m3_vector, 'r-', label = r'$m_3(t)$', linewidth=6)
plt.plot(t_vector, theta_s_vector, 'm-', label = r'$\theta_s(t)$', linewidth=6)
plt.plot(t_vector, m1hat_vector, 'b--', label = r'$\hat{m}_1(t)$', linewidth=6)
plt.plot(t_vector, m2hat_vector, 'k--', label = r'$\hat{m}_2(t)$', linewidth=6)
plt.plot(t_vector, m3hat_vector, 'r--', label = r'$\hat{m}_3(t)$', linewidth=6)
plt.plot(t_vector, thetahat_s_vector, 'm:', label = r'$\hat{\theta}_s(t)$', linewidth=6)
plt.grid()
plt.legend(loc='best', prop={'size': 27})
plt.xlabel(r"Time, $t$ [s]", fontsize=35)
plt.ylabel(r"Stocks [kg]", fontsize=35) 
plt.xticks(fontsize=40)
plt.yticks(fontsize=40)
plt.xlim(left=0)
plt.xticks([0, 20000, 40000, 60000])

 