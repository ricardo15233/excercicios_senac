def q_28():
    glr = float(input('largura:'))
    cpr = float(input('comprimento:'))
    
    area = glr * cpr
    
    if area < 100 :
        print('terreno popular')
    if area > 100 and area <500:
        print('terreno master')
    if area > 500 :
        print('terreno vip')