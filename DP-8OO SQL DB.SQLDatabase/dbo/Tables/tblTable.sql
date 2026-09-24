CREATE TABLE [dbo].[tblTable] (
    [Id]          INT            NOT NULL,
    [Description] NVARCHAR (255) NOT NULL,
    [CreatedDate] DATETIME       DEFAULT (getdate()) NOT NULL,
    PRIMARY KEY CLUSTERED ([Id] ASC)
);


GO

