import os
import sys
from collections import deque

class Process:
    def __init__(self, id, arrival_time, burst_time):
        self.wait_total = 0
        self.id = id
        self.arrival_time = int(arrival_time)
        self.burst_time = burst_time
        self.start_time = []
        self.end_time = []
        self.waiting_time = 0
        self.ta_time = 0 
        self.remaining_time = burst_time
        self.remaining_burst_time=burst_time

    def copy(self):
        # Create a new Process object with the same attributes
        new_process = Process(self.id, self.arrival_time, self.burst_time)
        # Copy over the end_time attribute
        new_process.end_time = self.end_time
        new_process.start_time = self.start_time
        return new_process

def FCFS(processes, y):
    print("FCFS ALGORITHM")
    current_time = 0
    outp = []
    processes.sort(key=lambda processes: processes.arrival_time)
    
    for i in range(y):
        processes[i].start_time = max(current_time, processes[i].arrival_time)
        processes[i].end_time = processes[i].start_time + processes[i].burst_time
        processes[i].waiting_time = processes[i].start_time - processes[i].arrival_time
        current_time = processes[i].end_time
        outp.append(processes[i])
    return outp

def SJF(processes):
    print("SJF ALGORITHM")
    y = len(processes)
    current_time = 0
    outp = []
    while len(outp) < y:
        eligible_processes = [process for process in processes if process.arrival_time <= current_time]
        
        if eligible_processes:
            shortest_process = min(eligible_processes, key=lambda process: process.burst_time)
            processes.remove(shortest_process)

            shortest_process.start_time = current_time
            shortest_process.end_time = current_time + shortest_process.burst_time
            shortest_process.ta_time = shortest_process.end_time - shortest_process.arrival_time
            shortest_process.waiting_time = shortest_process.ta_time - shortest_process.burst_time

            current_time = shortest_process.end_time
            outp.append(shortest_process)
        else:
            current_time += 1
    return outp

def SRTF(processes):
    print("SRTF ALGORITHM")
    total_waiting_time = 0
    y = len(processes)
    current_time = 0
    outp = []
    current_process = None
    while processes:
        eligible_processes = [process for process in processes if process.arrival_time <= current_time and process.remaining_time > 0]
        if not eligible_processes:
            current_time += 1
            continue
        
        shortest_process = min(eligible_processes, key=lambda process: process.remaining_time)
        
        if current_process is None:
            shortest_process.start_time = current_time
            current_process = shortest_process
        elif current_process.remaining_time > shortest_process.remaining_time:
            current_process.end_time = current_time
            outp.append(current_process.copy())  # Append a copy of current_process
            shortest_process.start_time = current_time
            current_process = shortest_process

        current_process.remaining_time -= 1
        
        if current_process.remaining_time == 0:
            current_process.end_time = current_time + 1
            current_process.ta_time = current_process.end_time - current_process.arrival_time
            current_process.waiting_time = current_process.ta_time - current_process.burst_time
            total_waiting_time += current_process.waiting_time
            outp.append(current_process)
            processes.remove(current_process)
            current_process = None  # Reset current process when it's done

        current_time += 1

    return outp

def processData(no_of_processes,z,processes):
        process_data = []
        for i in range(no_of_processes):
            temporary = []
            process_id = processes[i].id

            arrival_time = processes[i].arrival_time

            burst_time = processes[i].burst_time

            temporary.extend([process_id, arrival_time, burst_time, 0, burst_time])
            '''
            '0' is the state of the process. 0 means not executed and 1 means execution complete
            
            '''
            process_data.append(temporary)

        time_slice = z

        RR(process_data, time_slice)

def calculateWaitingTime(process_data):
        total_waiting_time = 0
        for i in range(len(process_data)):
            waiting_time = process_data[i][6] - process_data[i][4]
            '''
            waiting_time = turnaround_time - burst_time
            '''
            total_waiting_time = total_waiting_time + waiting_time
            process_data[i].append(waiting_time)
        average_waiting_time = total_waiting_time / len(process_data)
        '''
        average_waiting_time = total_waiting_time / no_of_processes
        '''
        return average_waiting_time

def RR(process_data, time_slice):
        start_time = []
        exit_time = []
        executed_process = []
        ready_queue = []
        s_time = 0
        process_data.sort(key=lambda x: x[1])
        '''
        Sort processes according to the Arrival Time
        '''
        while 1:
            normal_queue = []
            temp = []
            tempo=[]
            sstime=0
            for i in range(len(process_data)):
                if process_data[i][1] <= s_time and process_data[i][3] == 0:
                    present = 0
                    if len(ready_queue) != 0:
                        for k in range(len(ready_queue)):
                            if process_data[i][0] == ready_queue[k][0]:
                                present = 1
                    '''
                    The above if loop checks that the next process is not a part of ready_queue
                    '''
                    if present == 0:
                        temp.extend([process_data[i][0], process_data[i][1], process_data[i][2], process_data[i][4]])
                        ready_queue.append(temp)
                        temp = []
                    '''
                    The above if loop adds a process to the ready_queue only if it is not already present in it
                    '''
                    if len(ready_queue) != 0 and len(executed_process) != 0:
                        for k in range(len(ready_queue)):
                            if ready_queue[k][0] == executed_process[len(executed_process) - 1]:
                                ready_queue.insert((len(ready_queue) - 1), ready_queue.pop(k))
                    '''
                    The above if loop makes sure that the recently executed process is appended at the end of ready_queue
                    '''
                elif process_data[i][3] == 0:
                    temp.extend([process_data[i][0], process_data[i][1], process_data[i][2], process_data[i][4]])
                    normal_queue.append(temp)
                    temp = []
            if len(ready_queue) == 0 and len(normal_queue) == 0:
                break
            if len(ready_queue) != 0:
                if ready_queue[0][2] > time_slice:
                    '''
                    If process has remaining burst time greater than the time slice, it will execute for a time period equal to time slice and then switch
                    '''
                    start_time.append(s_time)
                    sstime=s_time
                    s_time = s_time + time_slice
                    e_time = s_time
                    exit_time.append(e_time)
                    executed_process.append(ready_queue[0][0])
                    for j in range(len(process_data)):
                        if process_data[j][0] == ready_queue[0][0]:
                            break
                    process_data[j][2] = process_data[j][2] - time_slice

                    tempo.extend([ready_queue[0][0],process_data[j][1],process_data[j][2],sstime,e_time])
                    print(f'P[{tempo[0]}] start time: {sstime} end time: {tempo[4]} | Waiting time: {tempo[3]-tempo[1]}')

                    ready_queue.pop(0)
                elif ready_queue[0][2] <= time_slice:
                    '''
                    If a process has a remaining burst time less than or equal to time slice, it will complete its execution
                    '''
                    start_time.append(s_time)
                    sstime=s_time
                    s_time = s_time + ready_queue[0][2]
                    e_time = s_time
                    exit_time.append(e_time)
                    executed_process.append(ready_queue[0][0])
                    for j in range(len(process_data)):
                        if process_data[j][0] == ready_queue[0][0]:
                            break
                    process_data[j][2] = 0
                    process_data[j][3] = 1
                    process_data[j].append(e_time)

                    tempo.extend([ready_queue[0][0],process_data[j][1],process_data[j][2],sstime,e_time])
                    print(f'P[{tempo[0]}] start time: {sstime} end time: {tempo[4]} | Waiting time: {process_data[j][5]-process_data[j][1]-process_data[j][4]}')


                    ready_queue.pop(0)
            elif len(ready_queue) == 0:
                if s_time < normal_queue[0][1]:
                    s_time = normal_queue[0][1]
                if normal_queue[0][2] > time_slice:
                    '''
                    If process has remaining burst time greater than the time slice, it will execute for a time period equal to time slice and then switch
                    '''
                    start_time.append(s_time)
                    sstime=s_time
                    s_time = s_time + time_slice
                    e_time = s_time
                    exit_time.append(e_time)
                    executed_process.append(normal_queue[0][0])
                    for j in range(len(process_data)):
                        if process_data[j][0] == normal_queue[0][0]:
                            break
                    process_data[j][2] = process_data[j][2] - time_slice
                elif normal_queue[0][2] <= time_slice:
                    '''
                    If a process has a remaining burst time less than or equal to time slice, it will complete its execution
                    '''
                    start_time.append(s_time)
                    sstime=s_time
                    s_time = s_time + normal_queue[0][2]
                    e_time = s_time
                    exit_time.append(e_time)
                    executed_process.append(normal_queue[0][0])
                    for j in range(len(process_data)):
                        if process_data[j][0] == normal_queue[0][0]:
                            break
                    process_data[j][2] = 0
                    process_data[j][3] = 1
                    process_data[j].append(e_time)
                    tempo.extend([process_data[j][0],process_data[j][1],process_data[j][2],sstime,e_time])
                    print(f'P[{tempo[0]}] start time: {sstime} end time: {tempo[4]} | Waiting time: {process_data[j][5]-process_data[j][1]-process_data[j][4]}')
                sstime=e_time
        t_time = calculateTurnaroundTime(process_data)
        w_time = calculateWaitingTime(process_data)
        printData(process_data, w_time, executed_process)
def calculateTurnaroundTime( process_data):
        total_turnaround_time = 0
        for i in range(len(process_data)):
            turnaround_time = process_data[i][5] - process_data[i][1]
            '''
            turnaround_time = completion_time - arrival_time
            '''
            total_turnaround_time = total_turnaround_time + turnaround_time
            process_data[i].append(turnaround_time)
        average_turnaround_time = total_turnaround_time / len(process_data)
        '''
        average_turnaround_time = total_turnaround_time / no_of_processes
        '''
        return average_turnaround_time
def printData(process_data, average_waiting_time, executed_process):
        process_data.sort(key=lambda x: x[0])
        '''
        Sort processes according to the Process ID
        '''
       # process list "Process_ID  Arrival_Time  Rem_Burst_Time   Completed  Original_Burst_Time  Completion_Time  Turnaround_Time  Waiting_Time")


        print(f'Average Waiting Time: {average_waiting_time}')

        #print(f'Sequence of Processes: {executed_process}')

def output(fname, outp, y):
    print(f"Printing output from {fname}\n")

    outp.sort(key=lambda process: process.start_time)

    for process in range(len(outp)):
        print(f"P[{outp[process].id}] start time: {outp[process].start_time} end time: {outp[process].end_time} | Waiting time: {outp[process].waiting_time}")
    average_waiting_time = sum(process.waiting_time for process in outp) / y
    print(f"Average waiting time: {'{:0.2f}'.format(average_waiting_time)}\n")

# Runs whole program
def main(fname):
    outp = None

    with open(fname, 'r') as f:
        x, y, z = map(int, f.readline().split())
        processes = []
        for i in range(y):
            p_id, arrival_time, burst_time = map(int, f.readline().split())
            processes.append(Process(p_id, arrival_time, burst_time))
        if not x==3:
            z = 1

    f.close()

    if x == 0:
        outp = FCFS(processes, y)
        output(fname, outp, y)
    elif x == 1:
        outp = SJF(processes)
        output(fname, outp, y)
    elif x == 2:
        outp = SRTF(processes)
        output(fname, outp, y)
    elif x == 3:
        processData(y,z,processes)
        

    

# Checks if file contents are correct (yes ? main() : exit)
def checkFile(fname):
    print(f"Checking {fname} contents...")
    y = 0
    x = 0
    valid = True
    processes = []

    # First line is not X Y Z
    try:
        with open(fname, 'r') as f:
            x, y, z = map(int, f.readline().split())
            # y does not match proceeding input lines
            try:
                for i in range(y):
                    p_id, arrival_time, burst_time = map(int, f.readline().split())
                    processes.append(Process(p_id, arrival_time, burst_time))
                try:
                    p_id, arrival_time, burst_time = map(int, f.readline().split())
                    print("Error: Process lines does not match the number of processes!")
                    valid = False
                except: # Goes here no more lines proceed
                    pass
            except: # Goes here if process lines are less than y
                print("Error: Process lines does not match the number of processes!")
                valid = False  
        f.close()
    except:
        print("Error: First line should only contain 3 integers!")
        valid = False
    
    # y is not 3-100
    if y < 3 or y > 100:
        print("Error: Processes should only be from 3 to 100!")
        valid = False
    
    # RR only: z is not 1-100
    if x == 3:
        if z < 1 or z > 100:
            print("Error: Time quantum value should only be from 1 to 100!")
            valid = False

    ## TODO: PANO KAPAG MERONG MAY SAME PROCESS ID
    
    if valid == False:
        sys.exit()
    else:
        # print(fname, "correct") ## delete
        main(fname)

# Checks if file name exists (yes ? checkFile() : ret)
def isFileExist(fname):
    if not fname.endswith('.txt'):
        fname += '.txt'

    if os.path.exists(os.path.join(os.getcwd(), fname)):
        checkFile(fname)
    else:
        print(fname, "not found.")

## FOR FASTER TESTING ONLY, UNCOMMENT FF LINES FOR FILE CHECKER ##
# checkFile("errorcheck1.txt")
main("sampleRR.txt") 
        
# Ask user for filename
# fname = input("Enter file to be processed: ")
# isFileExist(fname)