[DefaultOutputDestinationSettings = [DestinationDefinition = [Kind = "Reference", QueryName = "DefaultDestination", IsNewTarget = true], UpdateMethod = [Kind = "Replace"], DestinationTypeSettings = [Kind = "Table"]], StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "Financials_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared Financials = let
  Source = Excel.Workbook(Web.Contents("https://download.microsoft.com/download/1/4/E/14EDED28-6C58-4055-A65C-23B4DA81C4DE/Financial%20Sample.xlsx"), null, true),
  #"Navigation 1" = Source{[Item = "financials", Kind = "Table"]}[Data],
  #"Changed column type" = Table.TransformColumnTypes(#"Navigation 1", {{"Segment", type text}, {"Country", type text}, {"Product", type text}, {"Discount Band", type text}, {"Units Sold", type number}, {"Manufacturing Price", Int64.Type}, {"Sale Price", Int64.Type}, {"Gross Sales", Currency.Type}, {"Discounts", type number}, {" Sales", Currency.Type}, {"COGS", Currency.Type}, {"Profit", Currency.Type}, {"Date", type date}, {"Month Number", Int64.Type}, {"Month Name", type text}, {"Year", Int64.Type}})
in
  #"Changed column type";
shared Financials_DataDestination = let
  Pattern = FabricSql.Contents([CreateNavigationProperties = false, HierarchicalNavigation = true]),
  Navigation_1 = Pattern{[workspaceId = "b61f1fb3-db93-481e-a308-cb99db714dc0"]}[Data],
  Navigation_2 = Navigation_1{[sqlId = "40033d8e-0da2-4326-bf05-1576773c6fac"]}[Data],
  Navigation_3 = Navigation_2{[Schema = "SalesLT"]}[Data],
  TableNavigation = Navigation_3{[Name = "Financials"]}?[Data]?
in
  TableNavigation;
shared DefaultDestination = let
  Source = FabricSql.Contents([CreateNavigationProperties = false, HierarchicalNavigation = true]),
  Navigation = Source{[workspaceId = "b61f1fb3-db93-481e-a308-cb99db714dc0"]}[Data],
  #"Navigation 1" = Navigation{[sqlId = "40033d8e-0da2-4326-bf05-1576773c6fac"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Schema = "SalesLT"]}[Data]
in
  #"Navigation 2";
