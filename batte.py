import os
import subprocess
import time

confdir=os.getenv("HOME")+'/.config/battepy/config'

def conferror():
    try:os.system(f'rm {confdir}')
    except:...
    try:os.system(f'mkdir -p {os.getenv("HOME")+'/.config/battepy}'}')
    except:...
    os.system(f"echo '#time at seconds' >> {confdir}")
    os.system(f"echo '#low and critical-percents of battery when battePy send a notification' >> {confdir}")
    os.system(f"echo 'low=50' >> {confdir} && echo 'lowtime=5' >> {confdir}")
    os.system(f"echo 'critical=40' >> {confdir} && echo 'crittime=20' >> {confdir}")
    confread()
    return confread()


def confread():
    try:
        #чтение конфигфайла
        conf = [q[:-1] for q in open(confdir) if not q[0]=='#' and not q=='\n']
        #разбитие на понятные файлу значения
        for q in conf:
            q = q.split('=')
            if q[0]=='low':
                low=int(q[1])
            elif q[0]=='lowtime':
                lowtime=int(q[1])
            elif q[0]=='critical':
                critical=int(q[1])
            elif q[0]=='crittime':
                crittime=int(q[1])
        try:
            if low and lowtime and critical and crittime:
                pass
        except:return conferror()
    except:return conferror()
    return [low,lowtime,critical,crittime]
print(confread())
low, lowtime, critical, crittime=confread()

def main():
    print('началась батарея')
    flag=0
    #try:
    for q in range(1):
        while True:
            #смотри чёртову документашку блин, я сам не ефу, что это делает, а если кратко, выполняет команды в терминал и получает в переменную ответ от баша
            result = subprocess.run(['acpi'],capture_output=True, text=True)
            #делает типикал вывод из кучи каши
            out = result.stdout.strip()
        
            #разбиваем вывод команды на статус батареи(заряд/разряд) и заряд(%)
            if len(out.split(', '))==3:
                status, perc, trash = [x for x in out.split(', ')]
            else:
                status, perc= [x for x in out.split(', ')]
    
            #убираем проценты
            perc=int(perc[:-1])
            
            status = [x for x in status.split()][-1]
            
            #если разряжается, то проверяем заряд
            if status=='Discharging':
                #проверка заряда и уведомление
                if perc<=critical and flag==1:
                    os.system(f"notify-send '{perc}%' 'критический заряд батареи' --expire-time={lowtime*1000} -u critical")
                    os.system("paplay altlow.mp3")
                    flag=2
    
                elif perc<=low and flag==0:
                    os.system(f"notify-send '{perc}%' 'низкий заряд батареи' --expire-time={crittime*1000} -u normal")
                    os.system("paplay altlow.mp3")
    
                    flag=1
                else:...
            
            #если заряжается, восстанавливаем флаг
            else:
                flag=0
    
            
            #таймскип, чтоб не садить батарейку  
            time.sleep(30)
    
    
    #except:
        #os.system("notify-send 'troubles with battePy'")
        #time.sleep(60)
        #main()
main()
