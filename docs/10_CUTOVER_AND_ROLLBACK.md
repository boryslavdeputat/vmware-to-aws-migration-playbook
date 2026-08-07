# 10 - Cutover and rollback

## T-7

- Freeze list published  
- DNS TTL lowered  
- Agent lag healthy  
- Rollback authority named  
- Validation plan executed against test clone  

## T-0 order

1. IC starts bridge  
2. Stop app writes (ordered)  
3. Final delta  
4. Launch / migrate  
5. DNS / LB switch  
6. Validate (auth, app, jobs, integrations)  
7. Monitor 30-120 min  
8. GO stay / rollback  

## Rollback triggers (examples)

- Error rate > X for Y minutes  
- Auth broken for majority of users  
- Data lag never reached zero pre-cut  
