CREATE FUNCTION Security.fn_securitypredicate(@WardName as [nvarchar](50))
	RETURNS TABLE WITH SCHEMABINDING
AS
	RETURN SELECT 1 AS [fn_securitypredicate_result] FROM
		[dbo].[NurseToWardMap] n WHERE n.NurseName = USER_NAME() AND n.WardName = @WardName;

GO

