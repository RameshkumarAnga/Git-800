CREATE TABLE [dbo].[tblTable] (
    [Id]          INT            NOT NULL,
    [Description] NVARCHAR (255) NULL,
    [CreatedDate] DATETIME       DEFAULT (getdate()) NOT NULL,
    [Notes]       NVARCHAR (MAX) NULL,
    PRIMARY KEY CLUSTERED ([Id] ASC)
);


GO

