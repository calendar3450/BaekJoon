a=int(input())
for i in range(a):
    h,w,cos=map(int,input().split())
    if cos==h or cos%h==0:
        roomh=h
        roomw=cos//h
    else:
        roomh=cos%h
        roomw=(cos//h)+1
    if roomw>9:
        print(str(roomh)+str(roomw))
    else:
        print(str(roomh)+'0'+str(roomw))
        