def log_analyser(filepath):
    ip_dict={}
    hour_dict={}
    totals=0
    errors=0
    try:
        with open(filepath,mode="r",encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    parts = line.split()
                    if len(parts)<10:
                        continue
                    status=int(parts[-2])
                    time_str=parts[3].split(":")
                    if len(time_str)<4:
                        continue
                    ip=parts[0]
                    hour=int(time_str[1])
                except(ValueError,IndexError):
                    continue
                totals+=1
                if status>=400:
                    errors+=1
                ip_dict[ip]=ip_dict.get(ip,0)+1
                hour_dict[hour]=hour_dict.get(hour,0)+1
            if totals==0:
                print("No contents")
                return

    except FileNotFoundError:
        print(f"{filepath} does not exist")
        return
    except Exception as e:
        print(f"Unexpected error: {e}")
        return

    sorted_ip=sorted(ip_dict.items(),key = lambda x:x[1],reverse=True)
    sorted_hour=sorted(hour_dict.items(),key = lambda x:x[1],reverse=True)
    top_3_ip=sorted_ip[:3]
    top_1_hour,top_1_hour_count=sorted_hour[0]
    error_rate=errors*100/totals
    print("---网站日志分析报告---")
    print("[总览]")
    print(f"总请求数:{totals}")
    print("[高频IP Top 3]")
    for i,(ip,count) in enumerate(top_3_ip):
        print(f"{i},{ip},{count}次")
    print(f"流量高峰段{top_1_hour}")
    print(f"次数{top_1_hour_count}")
    print(f"错误请求：{errors}次")
    print(f"错误次数{errors}")
    print(f"错误率：{error_rate:.2f}%")

if __name__ == "__main__":
    log_analyser("access.log")


