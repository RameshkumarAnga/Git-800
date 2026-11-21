CREATE SECURITY POLICY [dbo].[SecPol]
    ADD FILTER PREDICATE [Security].[fn_securitypredicate]([WardName]) ON [dbo].[Patients]
    WITH (STATE = OFF);


GO

