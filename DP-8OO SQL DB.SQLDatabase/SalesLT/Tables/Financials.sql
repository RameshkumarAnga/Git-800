CREATE TABLE [SalesLT].[Financials] (
    [Segment]             NVARCHAR (MAX) NULL,
    [Country]             NVARCHAR (MAX) NULL,
    [Product]             NVARCHAR (MAX) NULL,
    [Discount Band]       NVARCHAR (MAX) NULL,
    [Units Sold]          FLOAT (53)     NULL,
    [Manufacturing Price] BIGINT         NULL,
    [Sale Price]          BIGINT         NULL,
    [Gross Sales]         MONEY          NULL,
    [Discounts]           FLOAT (53)     NULL,
    [ Sales]              MONEY          NULL,
    [COGS]                MONEY          NULL,
    [Profit]              MONEY          NULL,
    [Date]                DATE           NULL,
    [Month Number]        BIGINT         NULL,
    [Month Name]          NVARCHAR (MAX) NULL,
    [Year]                BIGINT         NULL
);


GO

