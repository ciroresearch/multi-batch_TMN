"""Implemented by Federico Zocco
    Last update: 9 November 2026
    
Calculation of the time-window circularity of the compartmental 
networks designed in [1].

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

epsilon = 1
c_fb = 0.2
mu_fb = 3 # l = 2
m1 = 5 # kg
m2 = 3 # kg
T_t = 3600 # 1 hour     
t1_out_1_4 = 5
t1_in_2_4 = t1_out_1_4 + T_t
t2_out_1_4 = t1_out_1_4 + 3*3600
t2_in_4_1 = t2_out_1_4
t1_in_4_1 = t1_out_1_4 
t3_out_1_4 = t2_out_1_4 + 3*3600  
t3_in_2_4 = t3_out_1_4 + T_t     
t1_out_5_3 = t3_out_1_4 - 0.5*3600 
t1_in_3_5 = t1_out_5_3   
t1_out_2_5 = t1_out_5_3 - T_t   
t2_out_2_5 = t1_out_5_3 + 3*3600  
t2_in_3_5 = t2_out_2_5 + T_t
t3_out_2_5 = t2_in_3_5 + 3*3600 
t3_in_3_5 = t3_out_2_5 + T_t
t1_out_3_8 = t3_in_3_5 + 2*3600
t1_out_8_6 = t1_out_3_8 + T_t
t2_out_3_8 = t1_out_8_6 + 3600
t2_out_8_6 = t2_out_3_8 + T_t
t1_out_6_9 = t2_out_8_6 + 2*3600
t1_out_9_7 = t1_out_6_9 + T_t
t2_out_6_9 = t1_out_9_7 + 0.5*3600
t2_out_9_7 = t2_out_6_9 + T_t
t1_in_7_9 = t1_out_9_7
t2_in_7_9 = t2_out_9_7
t_f = 25*3600 # second

    
integral_of_lambda_rem = (1/t_f) * \
(-epsilon*mu_fb*c_fb*(m1*(t2_in_4_1 - t1_in_4_1) \
                     + (m1+m2)*(t1_in_7_9 - t2_in_4_1) \
                    + (2*m1+m2)*(t2_in_7_9 - t1_in_7_9) \
                    + 2*(m1+m2)*(t_f - t2_in_7_9)))


integral_of_lambda_hat = (1/t_f) * \
(-epsilon*mu_fb*c_fb*(m1*(t2_in_4_1 - t1_in_4_1) \
                     + (m1+m2)*(t1_in_3_5 - t2_in_4_1) \
                    + (2*m1+m2)*(t2_in_3_5 - t1_in_3_5) \
                    + 2*(m1+m2)*(t_f - t2_in_3_5)))



# Integrals of lambda of nets in Section 3.1:    
# Net_l_1:
c_fb = 1
mu_fb = 1 # l = 0
m3 = 1
    
integral_of_lambda_1 = (1/t_f) * \
(-epsilon*mu_fb*c_fb*(m1*(t2_out_1_4 - t1_in_4_1) \
    + (m1+m2)*(t1_out_5_3 - t2_out_1_4) \
    + (2*m1+m2)*(t3_out_1_4 - t1_out_5_3) \
    + (2*m1+m2+m3)*(t2_in_3_5 - t3_out_1_4) \
    + (2*m1 + 2*m2 + m3)*(t3_in_3_5 - t2_in_3_5) \
    + (2*(m1+m2+m3))*(t_f - t3_in_3_5)))
    
# Net_l_2:
c_fb = 0.5
mu_fb = 1 # l = 0
    
integral_of_lambda_2 = (1/t_f) * \
(-epsilon*mu_fb*c_fb*(m1*(t2_out_1_4 - t1_in_4_1) \
    + (m1+m2)*(t1_out_5_3 - t2_out_1_4) \
    + (2*m1+m2)*(t3_out_1_4 - t1_out_5_3) \
    + (2*m1+m2+m3)*(t2_in_3_5 - t3_out_1_4) \
    + (2*m1 + 2*m2 + m3)*(t3_in_3_5 - t2_in_3_5) \
    + (2*(m1+m2+m3))*(t_f - t3_in_3_5)))
    
# Net_l_3:
c_fb = 0.5
mu_fb = 4 # l = 3
    
integral_of_lambda_3 = (1/t_f) * \
(-epsilon*mu_fb*c_fb*(m1*(t2_out_1_4 - t1_in_4_1) \
    + (m1+m2)*(t1_out_5_3 - t2_out_1_4) \
    + (2*m1+m2)*(t3_out_1_4 - t1_out_5_3) \
    + (2*m1+m2+m3)*(t2_in_3_5 - t3_out_1_4) \
    + (2*m1 + 2*m2 + m3)*(t3_in_3_5 - t2_in_3_5) \
    + (2*(m1+m2+m3))*(t_f - t3_in_3_5)))