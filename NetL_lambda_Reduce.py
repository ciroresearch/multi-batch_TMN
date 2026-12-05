"""Implemented by Federico Zocco
    Last update: 10 November 2026
    
Implementation and simulation of "lambda" of the 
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



# Compute lambda(t):
t_vector = range(0, t_f)
lambda_vector = np.zeros(t_f)
extraction_batch1_was_counted = 0 # flag equal to either 0 or 1
extraction_batch2_was_counted = 0
extraction_batch3_was_counted = 0
disposal_batch1_was_counted = 0
disposal_batch2_was_counted = 0
disposal_batch3_was_counted = 0


for t in t_vector:
    
    if t >= t1_out_1_4 and extraction_batch1_was_counted == 0:
        lambda_vector[t] = lambda_vector[t-1] + m1
        extraction_batch1_was_counted = 1
    
    elif t >= t2_out_1_4 and extraction_batch2_was_counted == 0:
        lambda_vector[t] = lambda_vector[t-1] + m2
        extraction_batch2_was_counted = 1
        
    elif t >= t3_out_1_4 and extraction_batch3_was_counted == 0:
        lambda_vector[t] = lambda_vector[t-1] + m3
        extraction_batch3_was_counted = 1
        
    elif t >= t1_out_5_3 and disposal_batch1_was_counted == 0:
        lambda_vector[t] = lambda_vector[t-1] + m1
        disposal_batch1_was_counted = 1
    
    elif t >= t2_in_3_5 and disposal_batch2_was_counted == 0:
        lambda_vector[t] = lambda_vector[t-1] + m2
        disposal_batch2_was_counted = 1
        
    elif t >= t3_in_3_5 and disposal_batch3_was_counted == 0:
        lambda_vector[t] = lambda_vector[t-1] + m3
        disposal_batch3_was_counted = 1
        
    else:
        lambda_vector[t] = lambda_vector[t-1]
        
lambda_vector = - lambda_vector
lambda_vector_c05_mu4 = 4*0.5*lambda_vector




# Compute \hat{lambda}(t):
t_vector = range(0, t_f)
lambdahat_vector = np.zeros(t_f)
extraction_batch1_was_counted = 0 # flag equal to either 0 or 1
extraction_batch2_was_counted = 0
disposal_batch1_was_counted = 0
disposal_batch2_was_counted = 0


for t in t_vector:
    
    if t >= t1_out_1_4 and extraction_batch1_was_counted == 0:
        lambdahat_vector[t] = lambdahat_vector[t-1] + m1
        extraction_batch1_was_counted = 1
    
    elif t >= t2_out_1_4 and extraction_batch2_was_counted == 0:
        lambdahat_vector[t] = lambdahat_vector[t-1] + m2
        extraction_batch2_was_counted = 1
        
    elif t >= t1_out_5_3 and disposal_batch1_was_counted == 0:
        lambdahat_vector[t] = lambdahat_vector[t-1] + m1
        disposal_batch1_was_counted = 1
    
    elif t >= t2_in_3_5 and disposal_batch2_was_counted == 0:
        lambdahat_vector[t] = lambdahat_vector[t-1] + m2
        disposal_batch2_was_counted = 1
        
    else:
        lambdahat_vector[t] = lambdahat_vector[t-1]
        
lambdahat_vector = - lambdahat_vector
lambdahat_vector_c02_mu3 = 3*0.2*lambdahat_vector






### Plots:   
# lambda(t):
plt.figure(figsize=(10, 10))
plt.plot(t_vector, lambda_vector_c05_mu4, 'r-', label = r'$\lambda(t) (c_{f,b} = 0.5$, $\mu_{f,b} = 4)$', linewidth=6)
plt.plot(t_vector, lambdahat_vector_c02_mu3, 'b-', label = r'$\hat{\lambda}(t) (c_{f,b} = 0.2$, $\mu_{f,b} = 3)$', linewidth=6)
plt.grid()
plt.legend(loc='center right', prop={'size': 27})
plt.xlabel(r"Time, $t$ [s]", fontsize=35)
plt.ylabel(r"Circularity, $\lambda$ [kg/s]", fontsize=35) 
plt.xticks(fontsize=40)
plt.yticks(fontsize=40)
plt.xlim(left=0)
plt.xticks([0, 20000, 40000, 60000])
            
  




 