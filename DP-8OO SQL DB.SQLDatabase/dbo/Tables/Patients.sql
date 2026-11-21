CREATE TABLE [dbo].[Patients] (
    [PatientId]    INT                                                                NOT NULL,
    [WardName]     NVARCHAR (50)                                                      NOT NULL,
    [PAN_Number]   CHAR (9) MASKED WITH (FUNCTION = 'partial(1, "XXXXXXX", 1)')       NOT NULL,
    [FirstName]    NVARCHAR (50)                                                      NOT NULL,
    [LastName]     NVARCHAR (50)                                                      NOT NULL,
    [Email]        NVARCHAR (50) MASKED WITH (FUNCTION = 'email()')                   NOT NULL,
    [City]         NVARCHAR (50)                                                      NULL,
    [PostalCode]   NVARCHAR (10)                                                      NULL,
    [MobileNumber] NVARCHAR (50) MASKED WITH (FUNCTION = 'partial(2, "XXXXXXXX", 0)') NOT NULL,
    PRIMARY KEY CLUSTERED ([PatientId] ASC)
);


GO

