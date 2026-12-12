from fastapi import HTTPException
def require_roles(user,*roles):
    if user.get("role") not in roles: raise HTTPException(403,"Insufficient role permissions")
