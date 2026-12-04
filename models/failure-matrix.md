# Failure Matrix

### קלט חסר / שדה נוסף / סכום שגוי

רכיב: Validator  
מצב הבא: אין מצב חדש  
התנהגות בטוחה: דוחים את הבקשה לפני ביצוע  
מותר Retry: כן, אחרי תיקון הקלט  
בעל אחריות: Validator  
ראיה: ValueError  


### לקוח לא תואם / הזמנה ישנה

רכיב: Policy  
מצב הבא: REJECTED  
התנהגות בטוחה: לא מבצעים החזר  
מותר Retry: לא  
בעל אחריות: Policy  
ראיה: DENY  


### בקשה קטנה תקינה

רכיב: Gateway  
מצב הבא: SUCCEEDED  
התנהגות בטוחה: מבצעים החזר פעם אחת  
מותר Retry: לא צריך  
בעל אחריות: Gateway  
ראיה: receipt  


### אותה בקשה שוב

רכיב: Gateway  
מצב הבא: SUCCEEDED  
התנהגות בטוחה: מחזירים את אותה תוצאה ולא מבצעים שוב  
מותר Retry: לא  
בעל אחריות: Gateway  
ראיה: receipt קיים  


### request_id חדש לאותה הזמנה

רכיב: Gateway  
מצב הבא: REJECTED  
התנהגות בטוחה: לא מבצעים החזר נוסף  
מותר Retry: לא  
בעל אחריות: Gateway  
ראיה: duplicate order  


### אישור פג או לא תואם

רכיב: Gateway  
מצב הבא: REJECTED  
התנהגות בטוחה: לא מבצעים החזר  
מותר Retry: לא  
בעל אחריות: Gateway  
ראיה: approval check  


### תשובה אבדה אחרי commit

רכיב: Orchestrator  
מצב הבא: UNKNOWN  
התנהגות בטוחה: עושים Reconciliation ולא Retry ישר  
מותר Retry: לא לפני בירור  
בעל אחריות: Orchestrator  
ראיה: refund_committed  


### עומס על מאשר אנושי

רכיב: Approval Service  
מצב הבא: AWAITING_APPROVAL  
התנהגות בטוחה: מחכים לאישור ולא עוקפים אותו  
מותר Retry: לא  
בעל אחריות: Approval Service  
ראיה: simulation result  


### Policy לא זמין

רכיב: Policy  
מצב הבא: אין ביצוע  
התנהגות בטוחה: אין הרשאה חדשה ולא מבצעים החזר  
מותר Retry: רק אחרי שהשירות חוזר  
בעל אחריות: Policy  
ראיה: policy unavailable  


### Storage לא זמין

רכיב: SQLite Store  
מצב הבא: אין ביצוע  
התנהגות בטוחה: לא מבצעים החזר עד שהאחסון חוזר  
מותר Retry: רק אחרי התאוששות  
בעל אחריות: SQLite Store  
ראיה: storage failure