
if __name__ == '__main__':
      records=[]
        
      for _ in range(int(input())):
    
        name = input()
        score = float(input())
        records.append([name,score])
    
scores=[score for name,score in records]
uniquescores=sorted(set(scores))
secondlowest=uniquescores[1]
    
result=[name for name,score in records if score==secondlowest]
result.sort()
    
for name in result:
     print(name)