# Lab 4 — Active Directory Account Lockout Verification

## What did I build and why?

I extended the SOC lab to collect domain controller Security events in Splunk. The test verified that an analyst could trace an account lockout to the affected user, the caller workstation, and the original Windows Security record.

## How did I test it?

1. I checked the effective fine-grained policy for `SOC-Test`. The policy set a threshold of three failed sign-ins, a 10-minute observation window, and a 15-minute lockout duration.
2. I submitted three incorrect passwords for the dedicated lab account on `SOC-LAB-PC01`. DC01 reported `badPwdCount = 3` and `LockedOut = True`.
3. I confirmed that `SOC-LAB-DC01` recorded Event ID `4740` with Windows Record ID `11319`, then found the matching event in Splunk.

## What broke and how did I fix it?

The DC01 Universal Forwarder still pointed to the earlier receiver at `192.168.56.1:9997`. I confirmed that DC01 could reach the VirtualBox SIEM at `192.168.100.30:9997`, updated the forwarder's destination, and restarted its service. Splunk subsequently showed DC01 Security, Application, and System events in the `main` index.

## What did I verify?

I matched Windows Record ID `11319` to Splunk `RecordNumber=11319`. Both showed `SOC-Test` as the locked account and `SOC-LAB-PC01` as the caller computer.

```spl
index=main host="SOC-LAB-DC01" source="WinEventLog:Security" EventCode=4740 RecordNumber=11319
```

## Evidence

1. **Effective policy for SOC-Test**  
   ![Effective fine-grained lockout policy](screenshots/01-SOC-Test-Effective-Lockout-Policy.webp)
2. **Lockout recorded on DC01**  
   ![Windows Security event 4740 with Record ID 11319](screenshots/02-DC01-Account-Lockout-Event-4740.webp)
3. **Matching event in Splunk**  
   ![Splunk event 4740 with RecordNumber 11319](screenshots/03-Splunk-DC01-Account-Lockout-4740.webp)
