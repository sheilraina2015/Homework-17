def shutdown():
    ans = str(input('do you want to shutdown system'))
    if ans == 'yes':
        print('system shutdown')
    else:
        print('sorry')
        shutdown()
        
shutdown()