"""Generated from the 0xinsider OpenAPI document by scripts/generate.py. Do not edit.

Every documented request body, response envelope and schema, as a ``TypedDict``.
They are annotations over the plain decoded JSON: an operation returns the
dictionary the API sent, unchanged, and these say what is in it. Nothing is
validated, converted or copied at runtime, so reading one costs nothing.

What the shapes promise, and what they deliberately do not:

* A key in the document's ``required`` list is a required key here. A key that
  is not is optional: the API omits it rather than sending null, and a missing
  key is not a zero. Read one with ``.get()`` and handle the absence.
* ``| None`` means the key is present and its value can be JSON null. Omitted
  and null are different facts; neither is a zero.
* An ``enum`` the API returns is typed ``Literal[...] | str``: the documented
  values are there for an editor to complete, and a value the API adds after
  this release is not a type error. An ``enum`` you SEND is a strict
  ``Literal``, so a typo fails before it spends a request. A ``const`` is exact,
  which is what lets a union narrow on it (``entry["state"] == "sealed"``).
* Keys the API adds after this release are in the dictionary at runtime, as
  received. A type checker will not know them: read one through
  ``client.request(...)``, which is typed ``Any``, or ``cast`` the value.

These are deferred annotations (PEP 563) written in the ``X | None`` form, so
nothing here is evaluated at import on any supported Python. Resolving them at
runtime with ``typing.get_type_hints`` needs Python 3.10 or newer; reading the
dictionaries does not.

``oxinsider._provenance.OPENAPI_SHA256`` identifies the document these were
generated from.
"""

from __future__ import annotations

from typing import Any, Literal, TypedDict, Union

__all__ = [
    "AccountIdentity",
    "AccountIdentityData",
    "AccountIdentityDataEntitlement",
    "AgentRegistration",
    "AgentRegistrationLiveAccess",
    "AgentRegistrationSandbox",
    "AnalyticInteger",
    "AnalyticNumber",
    "ApiDiscovery",
    "ApiErrorBody",
    "BatchGameHoldersItem",
    "BatchGetMarketCloseBody",
    "BatchGetMarketCloseResponse",
    "BatchGetMarketFlowBody",
    "BatchGetMarketFlowResponse",
    "BatchGetMarketIntelResponse",
    "BatchGetTradersBody",
    "BatchGetTradersResponse",
    "BatchMarketCloseItem",
    "BatchMarketFlowItem",
    "BatchRateLimitMeta",
    "BatchResponseMeta",
    "BatchTraderItem",
    "Candle",
    "CategoryLeader",
    "CategoryNumbers",
    "CategorySkill",
    "CategorySkillModelReadiness",
    "Clv",
    "ClvClose",
    "ClvClv",
    "ClvEntry",
    "ClvOutcome",
    "ClvUnavailableReason",
    "Combo",
    "ComboCoverage",
    "ComboCoverageCursor",
    "ComboDetail",
    "ComboFill",
    "ComboFillsResponse",
    "ComboLeg",
    "ComboLegMarket",
    "ComboLifecycleStats",
    "ComboLiveCount",
    "ComboResponse",
    "ComboTotals",
    "ComboWindowStats",
    "CombosSummary",
    "CombosSummaryResponse",
    "ContentSearchResult",
    "CounterpartyAnalysis",
    "CounterpartyExecution",
    "CounterpartyMakerPage",
    "CounterpartyMatchBreakdown",
    "CounterpartyParticipant",
    "CreateMcpJsonRpcResponseBody",
    "CreateMcpJsonRpcResponseResponse",
    "CreateMcpJsonRpcResponseResponseError",
    "CreateWebhookRequest",
    "CreateWebhookResponse",
    "CreateWebhookVerificationAttemptRequest",
    "CreateWebhookVerificationAttemptResponse",
    "DataQuality",
    "DataQualityGroup",
    "EdgeHunterBoard",
    "EdgeHunterBoardResponse",
    "EdgeHunterBoardUnranked1",
    "EdgeHunterCategorySkill",
    "EdgeHunterFunnelReport",
    "EdgeHunterMarketContext",
    "EdgeHunterMostHeld48hCutoff",
    "EdgeHunterObservation",
    "EdgeHunterObservationCoverage",
    "EdgeHunterObservationDegradationReason",
    "EdgeHunterObservationDeparture",
    "EdgeHunterObservationPlaceExit",
    "EdgeHunterObservationTerminalReason",
    "EdgeHunterObservationsResponse",
    "EdgeHunterOutcome",
    "EdgeHunterParticipant",
    "EdgeHunterPrice",
    "EdgeHunterRankedSignal",
    "EdgeHunterRow",
    "EdgeHunterSelection",
    "EdgeHunterSignal",
    "EdgeHunterSignalsResponse",
    "EdgeHunterSignalsResponseMeta",
    "EdgeHunterSignalsResponseMetaCategorySkillStatusCounts",
    "EdgeHunterSport",
    "EdgeHunterSportFunnelReport",
    "EventReplayEvent",
    "EventReplayEventPayload",
    "EventReplayFreshness",
    "EventReplayMeta",
    "EventReplayMetaCompleteness",
    "EventReplayMetaReplay",
    "EventReplayMetaReplayFilters",
    "EventReplayMetaRetention",
    "EventReplaySource",
    "ExactDecimal",
    "ExecutionModeKind",
    "ExploreEntry",
    "ExploreFacetValue",
    "ExploreFacets",
    "ExploreGroup",
    "ExploreMarket",
    "ExploreMarketFreshness",
    "ExploreMarketScoreComponents",
    "ExploreMarketsResponse",
    "ExploreStandalone",
    "ExportCompleteness",
    "ExportCounts",
    "ExportJobCancelledData",
    "ExportJobCancelledEvent",
    "ExportJobExpiredData",
    "ExportJobExpiredEvent",
    "ExportJobFailedData",
    "ExportJobFailedEvent",
    "ExportJobReadyData",
    "ExportJobReadyEvent",
    "ExportSourceRange",
    "ExportVolumeReconciliation",
    "FairPrice",
    "FairPriceFair",
    "FairPriceFee",
    "FairPriceGame",
    "FairPriceOutcome",
    "FairPriceQuote",
    "FairPriceQuoteBookDepthWithin2c1",
    "FairPriceThresholds",
    "FeeQuote",
    "FeeQuoteAllInPrice1",
    "FeeQuoteFeeSchedule",
    "FeeQuoteNextTier",
    "FeeQuoteOutcome",
    "FeeQuotePrice1",
    "FeeQuoteWallet1",
    "FeeQuoteWallet1MakerTier",
    "FeeQuoteWallet1TakerTier",
    "FreshnessFailure",
    "Game",
    "GameCompetitor",
    "GameCoverage",
    "GameFreshness",
    "GameHoldersItem",
    "GameMainLine",
    "GameMap",
    "GameMapState",
    "GameMarket",
    "GameMarketLiquidity",
    "GameMarketPriceBindingProvenance",
    "GameMarketPriceCompetitor",
    "GameMarketPriceIncomplete",
    "GameMarketPriceInvalid",
    "GameMarketPricePaired",
    "GameMarketPrices",
    "GameMarketProviderPrices",
    "GameMarketQuote",
    "GameMarketSettlement",
    "GameSharpMoney",
    "GameSharpMoneyAtKickoff1",
    "GameSharpMoneyAtKickoff1OutcomesItem",
    "GameSharpMoneyLegSide",
    "GameSharpMoneyOutcomesItem",
    "GameSharpMoneyOutcomesItemLegYesNo1",
    "GameSharpMoneySinceStart1",
    "GameSharpMoneySinceStart1OutcomesItem",
    "GameSharpMoneyTopWallet",
    "GameSharpMoneyVerdict",
    "GameSharpMoneyVerdict1",
    "GameSharpMoneyVerdict2",
    "GameSharpMoneyVerdict3",
    "GameSharpMoneyVerdict4",
    "GameSharpMoneyVerdict5",
    "GameSharpMoneyVerdict6",
    "GameSharpMoneyVerdict7",
    "GameSharpMoneyVerdict8",
    "GameSharpMoneyVerdict9",
    "GameSharpMoneyWallets",
    "GameStatus",
    "GameTournament",
    "GameTournamentLocation",
    "GameTrade",
    "GameTradeMarket",
    "GameTradeTrader",
    "GameVolume",
    "GamesCoverage",
    "GetApiDiscoveryResponse",
    "GetCategoryLeaderboardResponse",
    "GetClvResponse",
    "GetCoverageResponse",
    "GetEventReplaySinceResponse",
    "GetFairPriceResponse",
    "GetFeeQuoteResponse",
    "GetGameHoldersResponse",
    "GetGameResponse",
    "GetGameSharpMoneyResponse",
    "GetHealthResponse",
    "GetHealthResponseData",
    "GetHealthResponseDataSubsystems",
    "GetHealthResponseDataSubsystemsBackgroundJobs",
    "GetInsiderRadarFlagResponse",
    "GetLargeTradeResponse",
    "GetMarketCandlesResponse",
    "GetMarketCloseResponse",
    "GetMarketFlowResponse",
    "GetMarketHoldersResponse",
    "GetMarketIntelResponse",
    "GetMarketSnapshotResponse",
    "GetMarketTopHoldersResponse",
    "GetMarketWalletsInOutResponse",
    "GetPickOfTheDayArchiveResponse",
    "GetPickOfTheDayLedgerEntryResponse",
    "GetPickOfTheDayLedgerResponse",
    "GetPickOfTheDayResponse",
    "GetPickOfTheDayResponseData3",
    "GetPickOfTheDayResponseData3LockedPicksItem",
    "GetPickOfTheDayResponseData3PicksItem",
    "GetPickOfTheDayResponseData3PicksItemAfterReleaseSummary",
    "GetPickOfTheDayResponseData3ProofPendingPicksItem",
    "GetPickOfTheDayResponseData3ScheduledPicksItem",
    "GetPickOfTheDayStatsResponse",
    "GetPickOfTheDayWalletMarketsResponse",
    "GetPickOfTheDayWalletMarketsResponseData",
    "GetPickOfTheDayWalletMarketsResponseDataListed1",
    "GetPickOfTheDayWalletMarketsResponseDataListed2",
    "GetPickOfTheDayWalletMarketsResponseDataListed3",
    "GetPickOfTheDayWalletMarketsResponseDataMarketsItem",
    "GetPickOfTheDayWalletMarketsResponseDataPrinted1",
    "GetPositionTimelineResponse",
    "GetReportsResponse",
    "GetResolutionReportResponse",
    "GetSportLeaderboardResponse",
    "GetSuspiciousTradeResponse",
    "GetTraderCategoryRecordsResponse",
    "GetTraderClvResponse",
    "GetTraderContextResponse",
    "GetTraderCopyTestResponse",
    "GetTraderExportSnapshotResponse",
    "GetTraderGradeAtResponse",
    "GetTraderMarketsResponse",
    "GetTraderMarketsResponseDataItem",
    "GetTraderPnlResponse",
    "GetTraderResponse",
    "GetWhaleTradeResponse",
    "HolderCategoryEvidence",
    "HoldersAsOf",
    "InsiderRadarFlagRaisedEvent",
    "LargeExportPolicy",
    "LargeExportPolicyAsyncJob",
    "LargeExportPolicyDirectStreaming",
    "LargeExportPolicyRateLimit",
    "LargeExportPolicyV1Async",
    "LargePosition",
    "LargePositionHoldingsItem",
    "LargePositionMarket",
    "LargePositionTrader",
    "LargePositionsUpdatedData",
    "LargePositionsUpdatedEvent",
    "LargeTrade",
    "LargeTradeClv",
    "LargeTradeCoverage",
    "LargeTradeDetail",
    "LargeTradeHistoryMeta",
    "LargeTradeHistoryMetaCompleteness",
    "LargeTradeHistoryMetaSource",
    "LargeTradeInsertedV2Data",
    "LargeTradeInsertedV2Event",
    "LargeTradeMarket",
    "LargeTradeSubscriptionFilters",
    "LargeTradeTrader",
    "LargeTradesInsertedData",
    "LargeTradesInsertedEvent",
    "LeaderboardEntry",
    "LeaderboardExecutionMode",
    "LeaderboardLeagues",
    "LeaderboardLeaguesLeaguesItem",
    "LeaderboardPriceEdge",
    "LeaderboardResponseMeta",
    "LeaderboardSummary",
    "LeaderboardSummaryByGrade",
    "LeaderboardWindowVolume",
    "ListCategoryLeadersResponse",
    "ListFuturesResponse",
    "ListFuturesResponseDataItem",
    "ListFuturesResponseDataItemVolume",
    "ListGameMarketsResponse",
    "ListGameMarketsResponseDataItem",
    "ListGameMarketsResponseDataItemOutcomesItem",
    "ListGameMarketsResponseDataItemOutcomesItemQuote",
    "ListGameMarketsResponseDataItemSettlement",
    "ListGameMarketsResponseDataItemSharpMoney",
    "ListGameMarketsResponseDataItemSharpMoneyOutcomesItem",
    "ListGameMarketsResponseDataItemSharpMoneyOutcomesItemWallets",
    "ListGameMarketsResponseDataItemTradingTerms",
    "ListGameMarketsResponseDataItemTradingTermsFeeSchedule1",
    "ListGameMarketsResponseDataItemTradingTermsRewardAllocationsItem",
    "ListGameMarketsResponseDataItemTradingTermsTrading",
    "ListGameMarketsResponseDataItemVolume1",
    "ListGameMarketsResponseFamiliesItem",
    "ListGameMarketsResponseFamiliesItemVolume1",
    "ListGameMarketsResponseMainLines",
    "ListGameTradesResponse",
    "ListGamesResponse",
    "ListLargePositionsResponse",
    "ListLargeTradeCounterpartyExecutionsResponse",
    "ListLargeTradeCounterpartyMakersResponse",
    "ListLargeTradeHistoryResponse",
    "ListLargeTradesResponse",
    "ListLeaderboardLeaguesResponse",
    "ListLeaderboardResponse",
    "ListMarketPriceMovesResponse",
    "ListMarketTradesResponse",
    "ListMarketTradesResponseCoverage",
    "ListPositionsResponse",
    "ListPositionsResponseSnapshot",
    "ListPropsResponse",
    "ListPropsResponseCoverage",
    "ListPropsResponseDataItem",
    "ListPropsResponseDataItemOutcomesItem",
    "ListPropsResponseDataItemOutcomesItemQuote",
    "ListPropsResponseDataItemOutcomesItemQuoteBookDepthWithin2c1",
    "ListPropsResponseDataItemPlayer",
    "ListSettledMarketsResponse",
    "ListSmartMoneyFlowsResponse",
    "ListSuspiciousTradesResponse",
    "ListTradersGradeAtResponse",
    "ListTradersGradeAtResponseDataItem",
    "ListTradersGradeAtResponseDataItemObservation1",
    "ListTrendingWalletsResponse",
    "ListWebhookDeliveriesResponse",
    "ListWebhookEventsResponse",
    "ListWebhooksResponse",
    "ListWhaleTradeHistoryResponse",
    "ListWhaleTradesResponse",
    "LiveSportsScoreEntry",
    "LiveSportsUpdatedData",
    "LiveSportsUpdatedEvent",
    "MarketCandles",
    "MarketClose",
    "MarketCloseOutcomesItem",
    "MarketFlow",
    "MarketFlowMarket",
    "MarketFlowSharpMoney",
    "MarketFlowSharpMoneyTopPositionsItem",
    "MarketHolder",
    "MarketHolderCategoryWinRecord",
    "MarketHoldersMarket",
    "MarketHoldersScan",
    "MarketHoldersSideGradeUsd",
    "MarketHoldersSideGrades",
    "MarketHoldersTotals",
    "MarketPriceMovedData",
    "MarketPriceMovedDataBookDepthWithin2c1",
    "MarketPriceMovedDataConcurrentSharpFlow1",
    "MarketPriceMovedDataGameState1",
    "MarketPriceMovedEvent",
    "MarketSearchResult",
    "MarketSettledData",
    "MarketSettledDataSettlement",
    "MarketSettledEvent",
    "MarketSnapshot",
    "MarketSnapshotClarificationsItem",
    "MarketSnapshotFreshness",
    "MarketSnapshotLiquidity",
    "MarketSnapshotMarket",
    "MarketSnapshotOutcomesItem",
    "MarketSnapshotSettlement",
    "MarketSnapshotSports",
    "MarketSnapshotSportsLiveScore",
    "MarketSnapshotTopOfBook",
    "MarketSnapshotTrust",
    "MarketTopHolder",
    "MarketTopHolders",
    "MarketTopHoldersTotals",
    "MarketTrade",
    "MarketWalletNet",
    "MarketWalletsInOut",
    "MarketWalletsInOutSummary",
    "NotModifiedResponse",
    "OutcomeCandles",
    "PickHolder",
    "PickHolderAfterRelease",
    "PickHolderCategoryWinRecord",
    "PickHolderPriceEdge",
    "PickHolderPriceEdgeHold",
    "PickLeadBacker",
    "PickOfTheDay",
    "PickOfTheDayArchive",
    "PickOfTheDayArchiveDay",
    "PickOfTheDayArchiveEntry",
    "PickOfTheDayArchivePage",
    "PickOfTheDayArchiveSummary",
    "PickOfTheDayArchiveSummaryHitRate",
    "PickOfTheDayArchiveSummaryPicksItem",
    "PickOfTheDayAskComparison",
    "PickOfTheDayBackingExitedData",
    "PickOfTheDayBackingExitedEvent",
    "PickOfTheDayCommitmentPayload",
    "PickOfTheDayCommitmentPayloadV1",
    "PickOfTheDayCommitmentPayloadV2",
    "PickOfTheDayHitRate",
    "PickOfTheDayHitRateSeriesItem",
    "PickOfTheDayLedger",
    "PickOfTheDayLedgerEntry",
    "PickOfTheDayLedgerOpenedEntry",
    "PickOfTheDayLedgerSealedEntry",
    "PickOfTheDayLedgerUncommittedEntry",
    "PickOfTheDayLockedPick",
    "PickOfTheDayMarketExpectations",
    "PickOfTheDayMarketExpectationsWindowsItem",
    "PickOfTheDayNoEntitledPicks",
    "PickOfTheDayOutcomeStats",
    "PickOfTheDayOutcomeStatsConcentration",
    "PickOfTheDayOutcomeStatsDrawdown",
    "PickOfTheDayOutcomeStatsRollingItem",
    "PickOfTheDayPriceBasisReturn",
    "PickOfTheDayProfitFactor",
    "PickOfTheDayPublicSportsIdentity",
    "PickOfTheDayPublishedData",
    "PickOfTheDayPublishedEvent",
    "PickOfTheDayQualifyingExpert",
    "PickOfTheDaySeasonInfo",
    "PickOfTheDaySeasonRecord",
    "PickOfTheDaySettledData",
    "PickOfTheDaySettledEvent",
    "PickOfTheDaySportsIdentityTeam",
    "PickOfTheDayStats",
    "PickOfTheDayStatsBucket",
    "PickOfTheDayStatsDay",
    "PickOfTheDayStatsDayRecord",
    "PickOfTheDayStatsDayStreak",
    "PickOfTheDayStatsPickPeak",
    "PickOfTheDayStatsRarityPerformance",
    "PickOfTheDayStatsRarityPerformanceStreaks",
    "PickOfTheDayStatsRecords",
    "PickOfTheDayStatsRecordsSweeps",
    "PickOfTheDayStatsRecordsWinningDays",
    "PickOfTheDayStatsSections",
    "PickOfTheDayStatsSectionsSeriesItem",
    "PickOfTheDayStatsStreaks",
    "PickOfTheDayStatsSweepEntry",
    "PickOfTheDayStatsVoid",
    "PickOfTheDayTierDropRates",
    "PickOfTheDayUncommittedPayload",
    "PickOfTheDayWithdrawnData",
    "PickOfTheDayWithdrawnEvent",
    "PickSportsContext",
    "PickSportsTeam",
    "PlatformCapabilities",
    "PlatformCapabilityStatus",
    "Platforms",
    "PlatformsPlatforms",
    "PnlCorrection",
    "Position",
    "PositionExact",
    "PositionMarket",
    "PositionTimelineEvent",
    "PositionTrader",
    "PotdEntryAuthorization",
    "PriceMoveOutcomeAfter",
    "PriceMoveSubscriptionFilters",
    "ProofPendingPickSlot",
    "RedeliverWebhookDeliveryResponse",
    "RegisterAgentResponse",
    "ReportLargeTrade",
    "ReportPayload",
    "ReportPayloadCategoriesItem",
    "ReportPayloadGradeDistributionItem",
    "ReportReconciliation",
    "ReportSnapshot",
    "ReportSourceRange",
    "ResolutionReport",
    "ResolutionReportMarketsItem",
    "ResolutionReportMarketsItemTradersItem",
    "ResolutionReportTimeBasisCounts1",
    "ResponseMeta",
    "ScheduledPickSlot",
    "ScoreCell",
    "ScoreFormat",
    "SearchContentResponse",
    "SearchMarketsResponse",
    "SettledMarketData",
    "SettlementSubscriptionFilters",
    "SharpMoneyFlowDetectedData",
    "SharpMoneyFlowDetectedEvent",
    "SingleGame",
    "SmartMoneyFlowDetectedEvent",
    "SmartMoneyFlowMarket",
    "SmartMoneyFlowMarketMarket",
    "SmartMoneyFlowSharpMoney",
    "SnapshotCompleteness",
    "SnapshotState",
    "SportLeaderboard",
    "SportLeaderboardLeague1",
    "SportLeaderboardRowsItem",
    "SportLeaderboardRowsItemPriceEdge1",
    "StoredPriceMove",
    "SubmitWhaleDatasetBody",
    "SuspiciousTrade",
    "SuspiciousTradeClv",
    "SuspiciousTradeFlaggedData",
    "SuspiciousTradeFlaggedEvent",
    "SuspiciousTradeHedge1",
    "SuspiciousTradeHedge1LegsItem",
    "SuspiciousTradeMarket",
    "SuspiciousTradeResult",
    "SuspiciousTradeScores",
    "SuspiciousTradeTrader",
    "TennisPoints",
    "TennisRanking",
    "Trader",
    "TraderBreakdowns",
    "TraderCategoryRecord",
    "TraderCategoryRecords",
    "TraderCategoryScopeRecord",
    "TraderClv",
    "TraderClvExcluded",
    "TraderClvMeasured",
    "TraderClvMeasuredMarketCi95Cents1",
    "TraderContext",
    "TraderContextPositionSummary",
    "TraderCopyTest",
    "TraderCopyTestBuys",
    "TraderCopyTestBuysSettledWithFollowQuote",
    "TraderCopyTestEdgePoints",
    "TraderCopyTestExamplesItem",
    "TraderCopyTestFilters",
    "TraderCopyTestInterval95",
    "TraderCopyTestWindow",
    "TraderEntryPriceAnalysis",
    "TraderEntryPriceBucket",
    "TraderEntryPriceCoverage",
    "TraderEntryPriceUnbucketed",
    "TraderEsportsGameRecord",
    "TraderExecutionMode",
    "TraderExportArtifactManifest",
    "TraderExportCategoryWatermark",
    "TraderExportGeneration",
    "TraderExportJob",
    "TraderExportJobData",
    "TraderExportJobDataArtifact",
    "TraderExportPnlWatermark",
    "TraderExportPositionWatermark",
    "TraderExportSnapshot",
    "TraderExportSourceWatermarks",
    "TraderExportTradeWatermark",
    "TraderGradeAt",
    "TraderGradeAtObservation",
    "TraderHourlyPerformance",
    "TraderHourlyPerformanceEntriesItem",
    "TraderPnl",
    "TraderPnlExact",
    "TraderPnlInScope",
    "TraderPregamePriceEdge",
    "TraderPriceEdge",
    "TraderQuantMetrics",
    "TraderRiskMetrics",
    "TraderStats",
    "TraderStatsExact",
    "TraderStrategy",
    "TraderSyncedData",
    "TraderSyncedEvent",
    "TraderTimeBreakdownBand",
    "TraderTimeBreakdowns",
    "TraderTrust",
    "TrendingWallet",
    "TrendingWalletDailyPnlSeriesItem",
    "TrustCompleteness",
    "TrustFreshness",
    "TrustMetadata",
    "TrustReconciliation",
    "TrustSource",
    "UpdateWebhookRequest",
    "Usage",
    "UsageData",
    "UsageDataDailyUsage",
    "UsageDataMonthlyQuota",
    "UsageDataRateLimit",
    "VerifyWebhookRequest",
    "WalletGradeChangedData",
    "WalletGradeChangedEvent",
    "WebhookDelivery",
    "WebhookEndpoint",
    "WebhookEvent",
    "WebhookEventDescriptor",
    "WebhookEventType",
    "WebhookRetryPolicy",
    "WebhookSecretRotation",
    "WebhookStatus",
    "WebhookVerification",
    "WebhookVerificationAttempt",
    "WhaleDatasetArtifactManifest",
    "WhaleDatasetContinuation",
    "WhaleDatasetFilters",
    "WhaleDatasetGeneration",
    "WhaleDatasetJob",
    "WhaleDatasetJobData",
    "WhaleDatasetJobDataArtifact",
    "WhaleTraderSyncedEvent",
    "WhaleTradesInsertedEvent",
]


class _NotModifiedResponseRequired(TypedDict):
    object: Literal["not_modified"]
    # Always None: a 304 carries no body, and the cached one you already hold is still current.
    data: None


class NotModifiedResponse(_NotModifiedResponseRequired, total=False):
    """What an operation returns when ``if_none_match`` matched and the API answered 304.

    Keep the body you cached; ``etag`` is the validator to send on the next
    read. ``client.with_response.<method>(...)`` reports the same as
    ``.not_modified``.
    """

    etag: str | None


class GetApiDiscoveryResponse(TypedDict):
    object: Literal["api_discovery"]
    data: ApiDiscovery
    meta: ResponseMeta


class ApiDiscovery(TypedDict):
    # Canonical API origin for public V1 requests. Format: uri.
    api_base_url: str
    # Full agent-readable API reference. Format: uri.
    docs_url: str
    # Canonical web-origin OpenAPI JSON document. Format: uri.
    openapi_url: str
    # Unauthenticated API health endpoint. Format: uri.
    health_url: str
    authentication: Literal["Bearer API key required for data endpoints; discovery (/api/v1), health, coverage (/api/v1/coverage, and its deprecated alias /api/v1/platforms), the Pick of the Day commitment ledger (/api/v1/pick-of-the-day/ledger and /api/v1/pick-of-the-day/ledger/{pick_id}), and the MCP handshake (initialize, ping, tools/list on /api/v1/mcp) are public. A 401 carries WWW-Authenticate with the resource_metadata URL."]
    # RFC 9728 protected-resource metadata for the API origin: the document every V1 401 names in its WWW-
    # Authenticate challenge (resource, bearer_methods_supported, resource_documentation). The remote MCP server
    # has its own ...
    protected_resource_metadata_url: str
    # The complete authenticated route index: one entry per authenticated route this spec documents, in "<METHOD>
    # <path>" form, not a representative subset. GET /api/v1 is the unauthenticated entrypoint an agent hits
    # first, ...
    authenticated_routes: list[str]


class _ResponseMetaRequired(TypedDict):
    # Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    # accounting row and its log lines.
    request_id: str
    cached: bool
    # Advisory request weight (relative compute cost). 1 for simple reads; higher for heavier endpoints. Not a
    # credit/price.
    cost: int


class ResponseMeta(_ResponseMetaRequired, total=False):
    # Cache age in seconds. Omitted when the response was not cached, and also when it was cached but its age
    # cannot be established (an entry stored before its cache carried a computed instant). Never a placeholder: an
    # ...
    cache_age_s: int


class RegisterAgentResponse(TypedDict):
    object: Literal["agent_registration"]
    data: AgentRegistration
    meta: ResponseMeta


class AgentRegistration(TypedDict):
    """A sandbox key and the path to live access (#13959). Nothing is stored: the key cannot be listed or
    revoked and does not expire. Register again for a new one."""
    # The sandbox key. Send it as Authorization: Bearer <api_key> to the sandbox. The last 8 hex characters are a
    # checksum (the first 4 bytes of SHA-256 over the rest of the key), so the sandbox can tell a mistyped key
    # from a ...
    api_key: str
    # Always false: this key never reaches live data.
    livemode: Literal[False]
    environment: Literal["sandbox"]
    # Format: date-time.
    created_at: str
    sandbox: AgentRegistrationSandbox
    # What live data needs, and where each credential comes from. Both need a person: an account with an active
    # Pro subscription.
    live_access: AgentRegistrationLiveAccess


class AgentRegistrationSandbox(TypedDict):
    # The sandbox V1 base URL. Every documented operation answers here with example data, except GET
    # /api/v1/stream: a Server-Sent Events stream is a live connection rather than a body, so the sandbox answers
    # it with 400. ...
    api_base_url: str
    # A read to send with the key. Format: uri.
    first_request_url: str
    # The OpenAPI document, served by the sandbox. Format: uri.
    openapi_url: str


class AgentRegistrationLiveAccess(TypedDict):
    """What live data needs, and where each credential comes from. Both need a person: an account with an
    active Pro subscription."""
    # The production V1 base URL. Format: uri.
    api_base_url: str
    # What a live credential needs, in one sentence.
    requirement: str
    # Where a signed-in Pro user creates a live key (oxi_sk_live_). Format: uri.
    api_keys_url: str
    # RFC 8414 authorization server metadata, for an OAuth 2.1 grant the user approves. Format: uri.
    oauth_authorization_server_metadata_url: str
    # RFC 7591 dynamic client registration for public OAuth clients. Format: uri.
    oauth_registration_endpoint: str
    # The Pro plan. Format: uri.
    pricing_url: str
    # The authentication walkthrough for agents. Format: uri.
    auth_guide_url: str


class GetTraderResponse(TypedDict):
    object: Literal["trader"]
    data: Trader
    meta: ResponseMeta


class _TraderRequired(TypedDict):
    # Prefixed ID (trd_...).
    id: str
    address: str
    pnl: TraderPnl
    # Sports and esports markets only since 2026-10-27 (#29830): markets_traded and win_rate come from the
    # wallet's sports and esports record (pnl.in_scope), and total_volume from its stored trade days. A wallet
    # that traded ...
    stats: TraderStats
    # Data age and coverage for this trader body. Always present. Its six groups are sync (traders.last_synced,
    # covering synced_at and sync_status; it covered last_active until 2026-11-02, #32324, and no group covers ...
    data_quality: DataQuality
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class Trader(_TraderRequired, total=False):
    username: str
    grade: Literal["S", "A", "B", "C", "D", "F"] | str
    # Hot-streak tier (trailing-7d cross-sectional percentile); a separate axis from the all-time grade. Omitted
    # when there is no recent activity.
    streak_tier: Literal["hot", "rising", "neutral", "cooling", "cold"] | str
    score: float
    # Optional forecast score on the documented display scale. Null when unavailable.
    forecast_score: float
    # Optional 0-1 share of forecast_score that the trader's own resolved-market record supports, to two decimal
    # places. It rises toward 1 as more of the trader's markets resolve and never reaches it. Missing values
    # remain ...
    forecast_evidence: float
    rank: int
    strategy: TraderStrategy
    # Per-category rank context when expand=categories is requested. Values include available rank, category
    # totals, performance and record counts; scaled_total_pnl is a legacy alias of total_pnl. Its measurement
    # basis and ...
    category_strengths: dict[str, Any]
    # Deprecated since 2026-10-27 (#22187, #29589) and never sent. These advanced risk and performance metrics
    # covered every Polymarket market of the wallet, and wallet figures cover sports and esports markets only. ...
    quant_metrics: TraderQuantMetrics
    # When the wallet last traded: the later of its most recent recorded trade and its most recent trade seen on
    # Polymarket's live trade stream, which carries the taking side of each match and is written every 30 seconds
    # for ...
    last_active: str
    # When 0xinsider last completed a sync of the wallet (traders.last_synced), dated by the sync data_quality
    # group. Not when the wallet traded: read last_active for that. Format: date-time.
    synced_at: str
    # Where 0xinsider's sync of the wallet stands: pending (tracked, waiting for its first or next sync), syncing
    # (a sync is running now), synced (the last sync completed), failed (the last sync failed; it is retried
    # later), ...
    sync_status: Literal["pending", "syncing", "synced", "failed", "permanently_failed", "unknown"] | str
    # Field-level trust metadata. Present only when expand=trust or expand[]=trust is requested.
    trust: TraderTrust
    # Current evidence for observed and known categories (expand=categories or expand[]=categories). Omitted
    # unless expanded. Includes insufficient, stale, unknown and degraded rows; absence of a category is not proof
    # of ...
    category_records: list[CategorySkill]
    category_skill_model: CategorySkillModelReadiness
    # Edge over the price paid: the profile's Edge badge and the leaderboard's Edge measure (#32622). Present on
    # every read of a wallet with at least one settled sports or esports market of $20 or more at a known entry
    # price; ...
    price_edge: TraderPriceEdge
    # Additive (#37253): deterministic execution-mode classification over the wallet's settled sports and esports
    # $20+ sample markets (pregame_directional, in_play, two_sided, endgame_harvester, or mixed). Present once the
    # ...
    execution_mode: TraderExecutionMode
    # The profile's strategy measures over the wallet's sports and esports markets: P&L and win rate by UTC hour,
    # hold-time and first-trade-hour bands, position sizes with category concentration, and entry-price buckets
    # ...
    breakdowns: TraderBreakdowns
    # Whether category_strengths and category_records take the wallet's latest settlements (#36089). Present
    # exactly when expand=categories or expand[]=categories is requested.
    category_numbers: CategoryNumbers


class TraderPnl(TypedDict, total=False):
    # Deprecated since 2026-10-27 and never sent. It was Polymarket's all-time leaderboard P&L, which covered
    # every Polymarket market of the wallet, and wallet figures cover sports and esports markets only (#29830).
    # Read ...
    total: float
    # Deprecated since 2026-10-27 and never sent. It was Polymarket's net total P&L over every Polymarket market
    # of the wallet, and wallet figures cover sports and esports markets only (#29830). Read
    # pnl.in_scope.realized_pnl.
    net_total: float
    # Deprecated since 2026-10-27 and never sent. It was the neg-risk conversion correction to the wallet-wide
    # pnl.net_total and pnl.realized (#29830). Its sports and esports part is inside pnl.in_scope.realized_pnl.
    correction: PnlCorrection
    # true while 0xinsider is still checking some of the wallet's converted neg-risk markets with a sports or
    # esports event (not yet measured, measured and not yet checked for transfers, or its latest reads keep
    # failing), so ...
    correction_pending: bool
    # Deprecated since 2026-10-27 and never sent. It was native Polymarket realized P&L over every Polymarket
    # market of the wallet, and wallet figures cover sports and esports markets only (#29830). Read ...
    realized: float
    # Unrealized (mark-to-market) P&L in USD of the wallet's open positions on its synced sports and esports
    # markets: Polymarket's cashPnl, current value minus cost, summed over the positions still held, from the ...
    unrealized: float
    # Deprecated since 2026-10-27 and never sent: its one member was the lossless counterpart of the retired
    # pnl.realized (#29830).
    exact: TraderPnlExact
    # Additive (#27311): the wallet's sports and esports record, the figure the 0xinsider profile headlines, dated
    # by the sports_record data_quality group. Omitted until 0xinsider has computed the wallet's record; absent
    # ...
    in_scope: TraderPnlInScope


class _PnlCorrectionRequired(TypedDict):
    # The correction method.
    basis: Literal["neg_risk_conversion_v1"]
    # The correction in USD. Negative when Polymarket overstates the wallet.
    amount: float
    # The newest measurement among the measured markets. Format: date-time.
    as_of: str
    # Neg-risk markets whose measurement amount sums.
    markets_measured: int


class PnlCorrection(_PnlCorrectionRequired, total=False):
    """A derived 0xinsider correction to Polymarket's P&L, never a Polymarket value. Polymarket misbooks
    neg-risk conversions, in both directions: it puts cost on placeholder YES outcomes minted by a
    conversion and never books it as a loss (negative amount), and its position records leave out shares
    the wallet really got, such as YES minted by a conversion, so it books no P&L on them (positive
    amount). Per neg-risk market the wallet converted in, 0xinsider measures Polymarket's own activity
    cash against the sum of its position P&L, and sums the difference over every measured market whose
    shares did ..."""
    # Polymarket's net realized P&L plus amount. Since 2026-10-22 the grade reads this figure's sports and esports
    # share. Omitted when Polymarket's figure is.
    realized: float
    # Polymarket's net total P&L over every Polymarket market of the wallet, plus amount. Omitted when
    # Polymarket's figure is, and on leaderboard entries.
    net_total: float
    # Measured neg-risk markets left out because shares moved in or out of the wallet by direct transfer; they
    # keep Polymarket's figure. Omitted when none.
    markets_excluded: int


class TraderPnlExact(TypedDict):
    """Deprecated since 2026-10-27 and never sent: pnl.exact held the lossless counterpart of the retired
    wallet-wide pnl.realized (#29830). The member shape below is what the object held before; it is kept
    so existing type declarations still compile."""
    # Native Polymarket realized P&L plus credited maker and taker rebates, with fees included, from the trusted
    # matching `trader_trading_pnl.net_realized_pnl` snapshot.
    realized: ExactDecimal


class ExactDecimal(TypedDict):
    """A lossless decimal atom rendered from the canonical NUMERIC or provider value. The value is a
    decimal string and must be parsed with a decimal library; it is never a display string and must not
    be converted through a binary float. `scale` is the source decimal scale. The field is omitted when
    its source is unavailable."""
    # Plain decimal text at full source precision, including a minus sign for negative values and trailing zeros
    # when the source scale carries them. Parse as an arbitrary-precision decimal.
    value: str
    # Unit of the value, such as `USD`, `USD/share`, or `shares`.
    unit: str
    # Number of digits after the decimal point in `value`'s source atom.
    scale: int
    # Backend-owned source or derivation basis. Treat it as provenance, not as a display label.
    basis: str


class _TraderPnlInScopeRequired(TypedDict):
    # The rule behind realized_pnl: polymarket_sports_esports_v1 (Polymarket's sports and esports category figures
    # plus apportioned rebates) or sports_esports_split_v1 (the published realized figure split by cost). A new
    # ...
    basis: str
    # Sports and esports realized P&L in USD, display-safe. null when the split basis has no published realized
    # figure to split.
    realized_pnl: float | None
    # Sports and esports markets the wallet has traded, any status.
    markets: int
    # Of those, the settled markets: the wallet closed its position by selling out, or the market resolved. Its
    # P&L there is final.
    markets_resolved: int
    # Share of decided sports and esports markets the wallet won, 0 to 1. null with no decided market.
    win_rate: float | None
    # The wallet's markets outside sports and esports, which 0xinsider no longer lists: those it still stores,
    # those whose rows it deleted and counted, and those of other categories first traded since 2026-10-26, which
    # it ...
    markets_out_of_scope: int
    # When the record behind these figures was computed. Format: date-time.
    as_of: str


class TraderPnlInScope(_TraderPnlInScopeRequired, total=False):
    """A wallet's sports and esports record (#27311). basis names the rule behind realized_pnl (#29370):
    polymarket_sports_esports_v1 is Polymarket's own realized P&L for the wallet in its sports and
    esports categories, plus the wallet's maker and taker rebates apportioned by its sports and esports
    share of its Polymarket volume (by cost while Polymarket reports no overall volume) and the in-scope
    part of any published neg-risk conversion correction; sports_esports_split_v1, used until both of
    the wallet's category figures are confirmed, is Polymarket's published wallet-wide realized P&L
    (with any ..."""
    # Additive (#37253): USD deployed into sports and esports positions (trader_product_scope_records.cost_basis),
    # truncated to 2 decimal places when positive. Omitted when zero, on cached bodies written before this field,
    # ...
    cost_basis: float
    # Additive (#37253): return on sports and esports capital, realized_pnl divided by cost_basis, truncated to 4
    # decimal places. Sent only when the two describe the same positions (#39064): the wallet's 0xinsider record
    # and ...
    roi: float
    # Additive (#39064): why roi is omitted. no_cost_basis: the record holds less than one cent of cost, so
    # cost_basis is omitted too. no_polymarket_pnl: Polymarket has no realized figure for the wallet to divide or
    # to check ...
    roi_unavailable: Literal["no_cost_basis", "no_polymarket_pnl", "record_differs_from_polymarket"] | str
    # Additive (since 2026-11-11, #34333): sports and esports markets the wallet closed with a profit or a loss,
    # the divisor of win_rate. A market that closed at zero P&L is in neither count, so it can be below ...
    markets_decided: int
    # Additive (since 2026-11-11, #34333): measured from 5 decided markets (markets_decided), not_enough_data
    # below. It is the floor the 0xinsider leaderboards, profile and trade rows apply before they show a win rate,
    # so one ...
    win_rate_status: Literal["measured", "not_enough_data"] | str


class TraderStats(TypedDict, total=False):
    """Sports and esports markets only since 2026-10-27 (#29830): markets_traded and win_rate come from the
    wallet's sports and esports record (pnl.in_scope), and total_volume from its stored trade days. A
    wallet that traded no sports or esports market never gets a record: markets_traded is 0 and win_rate
    is omitted (since 2026-10-29, #30589, #30657). A wallet that trades only combos has no record
    either: both are omitted (since 2026-10-29, #30637)."""
    # Sports and esports markets the wallet traded, any status: pnl.in_scope.markets, dated by the sports_record
    # data_quality group. Omitted until the record is computed. 0 for a wallet that traded no sports or esports
    # ...
    markets_traded: int
    # Won over decided sports and esports markets, 0 to 1: pnl.in_scope.win_rate truncated to four places, dated
    # by the sports_record data_quality group. Omitted until the record is computed, while the wallet has no
    # decided ...
    win_rate: float
    # Deprecated since 2026-10-27 and never sent. It counted mark-to-market days over every Polymarket market of
    # the wallet (#29830). Read stats.all.win_days and stats.all.loss_days from GET /api/v1/trader/{address}/pnl,
    # ...
    daily_win_rate: float
    # Sports and esports USD volume, all time: the sum of every stored trade day's in-scope volume
    # (trader_trade_daily_rollups.in_scope_volume_total), the profile's Volume traded. Dated by the volume
    # data_quality group, which ...
    total_volume: float
    # Additive lossless counterpart to `total_volume`, present exactly when it is.
    exact: TraderStatsExact
    # Additive (since 2026-11-11, #34315): sports and esports markets the wallet closed with a profit or a loss,
    # the divisor of win_rate. A market that closed at zero P&L is in neither count, so it can be below ...
    markets_decided: int
    # Additive (since 2026-11-11, #34315): decided sports and esports markets the wallet closed with a profit;
    # win_rate is markets_won / markets_decided. Sent exactly when pnl.in_scope is, dated by the sports_record ...
    markets_won: int
    # Additive (since 2026-11-11, #34315): measured from 5 decided markets (markets_decided), not_enough_data
    # below. It is the floor the 0xinsider leaderboards, profile and trade rows apply before they show a win rate,
    # so one ...
    win_rate_status: Literal["measured", "not_enough_data"] | str


class TraderStatsExact(TypedDict):
    """Lossless counterparts for trader statistics. The object is present exactly when stats.total_volume
    is."""
    # stats.total_volume as an exact decimal: the sports and esports USD volume, the sum of every stored trade
    # day's `trader_trade_daily_rollups.in_scope_volume_total` (#29830). Polymarket's full-history wallet-wide
    # user ...
    total_volume: ExactDecimal


class _TraderStrategyRequired(TypedDict):
    # Observed trading style identifier. New rows use two_sided, category_focused, high_activity, diversified,
    # mixed, or unclassified, counted over the wallet's sports and esports markets only. Historical identifiers
    # remain ...
    strategy_type: str


class TraderStrategy(_TraderStrategyRequired, total=False):
    description: str
    confidence: float


class TraderQuantMetrics(TypedDict):
    """Deprecated since 2026-10-27 (#22187, #29589) and never sent. These advanced risk and performance
    metrics covered every Polymarket market of the wallet, and wallet figures cover sports and esports
    markets only. expand=quant_metrics is still accepted and adds nothing. For execution style and pre-
    kickoff edge read execution_mode and price_edge.pregame; for the sports and esports record read
    pnl.in_scope here, and GET /api/v1/trader/{address}/pnl for its daily series. The member shape below
    is what the object held before; it is kept so existing type declarations still compile."""
    # Trader smart score on a 0..100 display scale; higher is stronger. Null when unavailable.
    smart_score: float | None
    # Deprecated since 2026-10-27 (#22187) and never sent: quant_metrics stopped returning data on 2026-10-27. Use
    # execution_mode and price_edge.pregame to evaluate pre-kickoff directional wallets instead. Historical 0-100
    # ...
    copy_score: float | None
    # Sharpe ratio over the trailing 30 days (risk-adjusted return; higher is better). Magnitude can be large for
    # small samples. null when insufficient history.
    sharpe_30d: float | None
    # Sharpe ratio over the trailing 7 days (risk-adjusted return; higher is better). null when insufficient
    # history.
    sharpe_7d: float | None
    # Gross profit divided by gross loss; greater than 1 is profitable. Capped at 1000 when there are effectively
    # no losses. null when insufficient history.
    profit_factor: float | None
    # Share of the trader's last 30 days with realized P&L that closed positive, 0-1 (higher is more consistent).
    # A day with no realized P&L is not one of them, so the window can span months. null below 10 such days; null
    # ...
    edge_consistency: float | None
    # Cross-sectional percentile rank of the trader's Sharpe ratio versus all traders, 0-100. null when
    # insufficient history.
    sharpe_percentile: float | None
    # Cross-sectional percentile rank of profit factor versus all traders, 0-100. null when insufficient history.
    pf_percentile: float | None
    # Cross-sectional percentile rank of edge consistency versus all traders, 0-100. null when insufficient
    # history.
    consistency_percentile: float | None


class _DataQualityRequired(TypedDict):
    # fresh when every group is fresh, unavailable when every group is unavailable, stale when every group is
    # fresh or stale and at least one is stale, and partial in every other case.
    status: Literal["fresh", "stale", "partial", "unknown", "untracked", "unavailable"] | str
    # One entry per field group. Entries may be added in later releases, so match on group rather than on position
    # or length.
    field_groups: list[DataQualityGroup]


class DataQuality(_DataQualityRequired, total=False):
    """Compact data age and coverage for a response body, always present on the operations that publish it.
    Read status and as_of to decide whether to use the body at all, and field_groups to see which part
    is weak. Everything here comes from stored observation clocks, and each clocked group is judged
    against its writer's budget when the body is served, so a cached body reports the same ages and
    verdicts a freshly computed one does: meta.cached and meta.cache_age_s stay the only transport-time
    facts and neither makes this block newer. The per-field audit object is still available through ..."""
    # The oldest as_of among the groups that carry one: the age of the weakest clock this body rests on. Omitted
    # when no group carries a clock. Format: date-time.
    as_of: str


class _DataQualityGroupRequired(TypedDict):
    # Stable snake_case group name. Names are additive across releases, so match on the ones you know and ignore
    # the rest.
    group: str
    # The table and column that write this group, named so the verdict can be audited (for example
    # trader_rankings.computed_at).
    owner: str
    # fresh: served, as_of carries this group's real observation or computation clock, and that clock is no older
    # than max_age_s when the group carries one. stale: served and clocked, but as_of is older than max_age_s, so
    # the ...
    status: Literal["fresh", "stale", "partial", "unknown", "untracked", "unavailable"] | str


class DataQualityGroup(_DataQualityGroupRequired, total=False):
    """One group of response fields that share a writer and therefore share a clock."""
    # When this group's values were observed or computed. Omitted whenever the read cannot measure it, and never
    # filled with the serialization time, the cache time, or another group's clock. Format: date-time.
    as_of: str
    # Why the status is not fresh. Omitted when it is.
    reason: str
    # The longest gap in seconds this group's writer leaves between refreshes on its schedule: the age past which
    # the group reads stale instead of fresh. Omitted when the writer keeps no schedule its clock could fall
    # behind ...
    max_age_s: int


class _TraderTrustRequired(TypedDict):
    # Since 2026-10-27 always not_computed: pnl.total is retired and never sent (#29830). The key stays so the
    # object keeps its shape.
    total_pnl: TrustMetadata
    # Since 2026-10-27 always not_computed: pnl.realized and pnl.exact are retired and never sent (#29830). The
    # key stays so the object keeps its shape.
    realized_pnl: TrustMetadata
    # Since 2026-10-27 always not_computed: pnl.net_total is retired and never sent (#29830). The key stays so the
    # object keeps its shape.
    net_total_pnl: TrustMetadata
    unrealized_pnl: TrustMetadata
    # Computed, owned by trader_product_scope_records (markets) and dated by the record's computed_at, since
    # 2026-10-27 (#29830). For a wallet that traded no sports or esports market, which never gets a record, owned
    # by ...
    markets_traded: TrustMetadata
    # Computed, owned by trader_product_scope_records (win_rate) and dated by the record's computed_at, since
    # 2026-10-27 (#29830).
    win_rate: TrustMetadata
    # Since 2026-10-27 always not_computed: stats.daily_win_rate is retired and never sent (#29830). The key stays
    # so the object keeps its shape.
    daily_win_rate: TrustMetadata
    # Computed, owned by trader_trade_daily_rollups (in_scope_volume_total) and dated by traders.last_synced,
    # since 2026-10-27 (#29830).
    total_volume: TrustMetadata
    grade: TrustMetadata
    score: TrustMetadata
    forecast_score: TrustMetadata
    forecast_evidence: TrustMetadata
    rank: TrustMetadata
    streak_tier: TrustMetadata
    strategy: TrustMetadata
    category_strengths: TrustMetadata
    quant_metrics: TrustMetadata
    last_active: TrustMetadata
    synced_at: TrustMetadata
    sync_status: TrustMetadata
    category_records: TrustMetadata
    category_skill_model: TrustMetadata


class TraderTrust(_TraderTrustRequired, total=False):
    """Field-level trust metadata returned only when GET /api/v1/trader/{address} includes expand=trust. A
    field served with a clock takes its data_quality group's verdict: freshness.status is that group's
    fresh or stale, with its as_of and max_age_s, so the two never disagree (since 2026-11-15, #35613)."""
    # Deprecated since 2026-10-27 and never sent: it was present only with pnl.correction, which is retired
    # (#29830).
    pnl_correction: TrustMetadata


class TrustMetadata(TypedDict):
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be
    cached, stale, partial, computed, or provider-unavailable. Unavailable provider values must be
    represented with explicit metadata instead of fabricated zeros or empty arrays."""
    source: TrustSource
    freshness: TrustFreshness
    reconciliation: TrustReconciliation
    completeness: TrustCompleteness


class _TrustSourceRequired(TypedDict):
    kind: Literal["provider", "database", "cache", "computed", "client_input", "unavailable"] | str
    # Provider, table/read-model, cache, or service that owns the value.
    owner: str


class TrustSource(_TrustSourceRequired, total=False):
    """Source metadata for a trust-critical value. Providers and DB/read models own business truth; clients
    should not infer missing provider facts from titles, slugs, zeros, or empty arrays."""
    # Provider field, DB column, or computed field name when applicable.
    field: str


class _TrustFreshnessRequired(TypedDict):
    status: Literal["fresh", "refreshing", "stale", "not_live", "unknown", "unavailable"] | str


class TrustFreshness(_TrustFreshnessRequired, total=False):
    """Freshness metadata for a trust-critical value. This is separate from transport cache fields in
    ResponseMeta."""
    # Format: date-time.
    as_of: str
    max_age_s: int


class _TrustReconciliationRequired(TypedDict):
    status: Literal["provider_backed", "db_mirror", "computed", "partial", "not_applicable", "unavailable"] | str


class TrustReconciliation(_TrustReconciliationRequired, total=False):
    """How provider-owned facts were reconciled with stored/read-model values."""
    detail: str


class _TrustCompletenessRequired(TypedDict):
    status: Literal["complete", "partial", "not_computed", "not_applicable", "unavailable"] | str


class TrustCompleteness(_TrustCompletenessRequired, total=False):
    """Whether the described value or result set is complete for its stated contract."""
    detail: str


class CategorySkill(TypedDict):
    """Forward-only category evidence from observed Polymarket taker fills in the [0.05, 0.85] pre-kickoff
    forecasting band. Status is category eligibility, not a global letter grade or a guarantee of
    positive edge. Scores are probability differences. Unknown and degraded rows withhold scores.
    Coverage is partial; observation counts are not lifetime market counts."""
    status: Literal["live", "insufficient", "stale", "unknown", "degraded"] | str
    model_version: str
    taxonomy_version: str | None
    platform: Literal["polymarket"]
    scope: Literal["observed_goldsky_primary_taker_fill"]
    source_coverage: Literal["partial_whale_threshold_fills", "graded_wallet_fills"] | str
    canonical_category: str
    # Format: date-time.
    as_of: str
    # Format: date-time.
    source_last_success_at: str | None
    # Format: date-time.
    observation_started_at: str
    # Format: date-time.
    latest_observation_at: str | None
    independent_event_count: int
    resolved_condition_count: int
    unresolved_observation_count: int
    edge_mean: float | None
    edge_sd: float | None
    edge_se: float | None
    edge_lower_95: float | None
    # Empirical-Bayes shrunk equal-event calibration edge pulled toward 0.0 across independent pre-kickoff events;
    # null when status withholds scores or before the row's next projection pass.
    edge_shrunk: float | None
    brier_event_avg: float | None


class CategorySkillModelReadiness(TypedDict):
    """Model-wide readiness, read in the same database snapshot as category_records. Individual category
    rows retain their own status."""
    status: Literal["live", "insufficient", "stale", "unknown", "degraded"] | str
    model_version: str
    taxonomy_version: str
    # Format: date-time.
    observation_started_at: str
    # Format: date-time.
    as_of: str
    # Format: date-time.
    source_last_success_at: str | None


class _TraderPriceEdgeRequired(TypedDict):
    # Settled sports and esports markets of $20 or more at a known entry price that the edge is measured over.
    markets: int
    # Share of those markets whose bought side won, 0-1.
    hit_rate: float
    # Mean entry price paid, 0-1.
    avg_price: float
    # hit_rate minus avg_price, full precision, before any shrink.
    edge: float
    # Whether the edge ranks. ranked: at least 30 such markets, and the share of the decided ones that made money
    # at settlement within 10 points of the win rate over the same markets. too_few_markets: fewer than 30. ...
    status: Literal["ranked", "too_few_markets", "sample_mismatch"] | str


class TraderPriceEdge(_TraderPriceEdgeRequired, total=False):
    """Edge over the price paid (#32270, #32622): how often the side a wallet bought won, minus the average
    price it paid, over its settled sports and esports markets of $20 or more at a known entry price.
    Probabilities throughout: edge 0.012 is 1.2 percentage points. The same figures as
    LeaderboardPriceEdge, plus the shrunk edge the profile badge and the leaderboard show. No hold: a
    hold is a fact of a leaderboard row, not of the wallet."""
    # The edge the profile badge shows and the leaderboard ranks: edge pulled toward field_average by how short
    # the record is. A short record moves most of the way to the average; a long one keeps nearly all of its own
    # edge. ...
    shrunk_edge: float
    # The mean edge of every ranked wallet that traded in the last 180 days, the value shrunk_edge is pulled
    # toward. Present only with shrunk_edge.
    field_average: float
    # Additive (#37253): pre-kickoff subset of the wallet's settled sports and esports $20+ price-edge sample,
    # restricted to markets whose last fill preceded kickoff (markets.game_start_time). Omitted when the wallet
    # has 0 ...
    pregame: TraderPregamePriceEdge


class _TraderPregamePriceEdgeRequired(TypedDict):
    # Settled pre-kickoff sports and esports $20+ markets at a known entry price.
    markets: int
    # Share of those pre-kickoff markets whose bought side won, 0-1.
    hit_rate: float
    # Mean entry price paid across those pre-kickoff markets, 0-1.
    avg_price: float
    # Pre-kickoff hit_rate minus avg_price, full precision, before shrinkage.
    edge: float
    # Pre-kickoff edge pulled toward 0.0 by sample size: (markets / (markets + 30)) * edge.
    shrunk_edge: float
    # Whether the pre-kickoff edge clears PriceEdge's sample bar. ranked: at least 30 pre-kickoff priced settled
    # markets, with the share of decided ones won at settlement within 10 percentage points of the pre-kickoff
    # sample ...
    status: Literal["ranked", "too_few_markets", "sample_mismatch"] | str


class TraderPregamePriceEdge(_TraderPregamePriceEdgeRequired, total=False):
    """Pre-kickoff settled sports and esports price-edge sample (#37253): how often the side a wallet
    bought won minus the average price paid, over settled $20+ sports and esports markets in buckets of
    at least 5 samples whose last fill preceded kickoff (trader_category_bucket_stats.pregame_*,
    #36825). Probabilities throughout: edge 0.012 is 1.2 percentage points."""
    # Realized P&L in USD across the wallet's pre-kickoff $20+ settled sample markets, truncated to 2 decimal
    # places.
    realized_pnl: float


class _TraderExecutionModeRequired(TypedDict):
    mode: ExecutionModeKind
    # Settled sports and esports $20+ sample markets backing this classification.
    resolved_markets: int
    # Resolved sample markets where the wallet bought shares on both outcomes.
    two_sided_markets: int
    # two_sided_markets divided by resolved_markets, truncated to 4 decimal places.
    two_sided_share: float
    # One-sided calibration sample markets whose last fill preceded kickoff.
    pregame_markets: int
    # One-sided calibration sample markets traded at or after kickoff (or without a kickoff timestamp).
    in_play_markets: int


class TraderExecutionMode(_TraderExecutionModeRequired, total=False):
    """Execution-mode summary over a wallet's settled sports and esports $20+ sample markets (#37253),
    separating pre-kickoff directional forecasters from live reactive traders, two-sided spread traders,
    and high-probability endgame harvesters. Present from 5 resolved sample markets."""
    # pregame_markets divided by one-sided calibration sample markets, truncated to 4 decimal places. Omitted when
    # the wallet has 0 one-sided calibration markets.
    pregame_share: float
    # Mean entry price across one-sided sports and esports calibration sample markets, truncated to 4 decimal
    # places. Omitted when the wallet has 0 one-sided calibration markets.
    avg_entry_price: float


# Deterministic execution-mode label (#37253, #38061). Evaluated in order over at least 5 resolved $20+ sample
# markets in scope: two_sided when two_sided_share >= 0.50; else endgame_harvester when avg_entry_price >= 0.93
# with at least 5 one-sided calibration markets; else pregame_directional when ...
ExecutionModeKind = Union[Literal["pregame_directional", "in_play", "two_sided", "endgame_harvester", "mixed"], str]


class TraderBreakdowns(TypedDict):
    """The profile's strategy measures (expand=breakdowns, #32622), the same figures as the wallet
    profile's Insights and Performance breakdown cards. Every figure counts the wallet's sports and
    esports markets only, from the same read the profile makes."""
    hourly_performance: TraderHourlyPerformance
    time_breakdowns: TraderTimeBreakdowns
    # Position sizes and category concentration. null when the wallet has no sports or esports position with
    # trades, or its stored markets carry no freshness clock yet.
    risk_metrics: TraderRiskMetrics | None
    entry_price_analysis: TraderEntryPriceAnalysis


class TraderHourlyPerformance(TypedDict):
    """P&L and win rate by the UTC hour of the wallet's first trade in each settled sports or esports
    market."""
    # One entry per UTC hour that has a settled market; an hour with none is absent.
    entries: list[TraderHourlyPerformanceEntriesItem]
    # The hour with the highest win_rate. null when no entry exists. Picked over every hour, an hour of one
    # decided market included: best_measured_hour is the pick behind the decided-market floor.
    best_hour: int | None
    # best_hour's win_rate, percentage 0-100. null exactly when best_hour is.
    best_win_rate: float | None
    # The hour with the lowest win_rate. null when no entry exists. Picked over every hour, an hour of one decided
    # market included: worst_measured_hour is the pick behind the decided-market floor.
    worst_hour: int | None
    # worst_hour's win_rate, percentage 0-100. null exactly when worst_hour is.
    worst_win_rate: float | None
    # best_win_rate minus worst_win_rate, percentage points. null when either is null.
    spread_pp: float | None
    # true when at least 12 hours have markets and every one of them has the same P&L sign, so the hour-to-hour
    # spread says little about timing.
    is_approximate: bool
    # Additive (since 2026-11-11, #34355): the hour with the highest win_rate among entries whose win_rate_status
    # is measured (5 or more decided markets), so one lucky market is never the best hour at 100%. The 0xinsider
    # ...
    best_measured_hour: int | None
    # Additive (since 2026-11-11, #34355): best_measured_hour's win_rate, percentage 0-100. null exactly when
    # best_measured_hour is.
    best_measured_win_rate: float | None
    # Additive (since 2026-11-11, #34355): best_measured_win_rate minus worst_measured_win_rate, percentage
    # points. null exactly when best_measured_hour is.
    measured_spread_pp: float | None
    # Additive (since 2026-11-11, #34355): the hour with the lowest win_rate among entries whose win_rate_status
    # is measured. Equal to best_measured_hour when one hour is measured. null exactly when best_measured_hour is.
    worst_measured_hour: int | None
    # Additive (since 2026-11-11, #34355): worst_measured_hour's win_rate, percentage 0-100. null exactly when
    # worst_measured_hour is.
    worst_measured_win_rate: float | None


class TraderHourlyPerformanceEntriesItem(TypedDict):
    # UTC hour of the first trade, 0-23.
    hour: int
    # Settled markets first traded in this hour.
    markets: int
    # Of those, the markets that made money at settlement.
    wins: int
    # wins over the decided markets (settled with a nonzero P&L), as a percentage 0-100. 0 when no market of the
    # hour is decided: read it with wins and markets.
    win_rate: float
    # Realized P&L of those markets, USD.
    total_pnl: float
    # total_pnl over markets, USD.
    avg_pnl: float
    # Additive (since 2026-11-11, #34349): the hour's settled markets with a nonzero P&L, win_rate's divisor.
    markets_decided: int
    # Additive (since 2026-11-11, #34349): measured from 5 decided markets (markets_decided), not_enough_data
    # below, the floor the 0xinsider profile applies before it shows an hour's win rate, so one lucky market never
    # reads ...
    win_rate_status: Literal["measured", "not_enough_data"] | str


class TraderTimeBreakdowns(TypedDict):
    """The hold-time and first-trade-hour bands of the profile's Performance breakdown card, over the
    wallet's sports and esports markets with a realized P&L."""
    # One row per band of time from the wallet's first to its last trade in a market: < 1h, 1h – 1d, 1 – 3d, 3 –
    # 7d, 1 – 4w, > 4w. A band with no market is absent.
    by_duration: list[TraderTimeBreakdownBand]
    # One row per four-hour UTC band of the wallet's first trade in a market: 00-03, 04-07, 08-11, 12-15, 16-19,
    # 20-23. A band with no market is absent.
    by_hour_bucket: list[TraderTimeBreakdownBand]
    # One-line summaries keyed by breakdown (by_duration, by_hour_bucket), from bands of at least 5 markets with a
    # known P&L. A key is present only when there is a summary.
    insights: dict[str, str]


class _TraderTimeBreakdownBandRequired(TypedDict):
    # The band's label.
    category_value: str
    # Markets with a realized P&L in the band.
    n_markets: int
    # Resolved markets that made money over resolved markets with a nonzero P&L, 0-1. null when none is decided.
    win_rate: float | None
    # total_pnl over n_markets, USD.
    expectancy: float | None
    # Gross profit over gross loss. null when the band has no loss.
    profit_factor: float | None
    # Realized P&L of the band's markets, USD.
    total_pnl: float | None


class TraderTimeBreakdownBand(_TraderTimeBreakdownBandRequired, total=False):
    """One band of a time breakdown."""
    # Additive (since 2026-11-11, #34349): the band's resolved markets that made money, win_rate's numerator.
    # Present on every band.
    markets_won: int
    # Additive (since 2026-11-11, #34349): the band's resolved markets with a nonzero P&L, win_rate's divisor.
    # Present on every band.
    markets_decided: int
    # Additive (since 2026-11-11, #34349): measured from 5 decided markets (markets_decided), not_enough_data
    # below, the floor the 0xinsider profile applies before it shows a band's win rate, so one lucky market never
    # reads ...
    win_rate_status: Literal["measured", "not_enough_data"] | str


class TraderRiskMetrics(TypedDict):
    """Position sizes over the wallet's sports and esports positions with trades, and how concentrated its
    volume is across categories. Each measure is an analytic value: read state before value. The four
    size measures are not_computed while any position's cost is unknown; the counts are always measured."""
    # Mean cost basis of a position, USD.
    avg_position_size: AnalyticNumber
    # Median cost basis of a position, USD.
    median_position_size: AnalyticNumber
    # Largest cost basis of a position, USD.
    max_position_size: AnalyticNumber
    # Population standard deviation of the cost basis, USD.
    position_size_stddev: AnalyticNumber
    # Sports and esports positions with trades.
    total_positions: int
    # Positions whose cost is more than twice the mean.
    large_position_count: int
    # Herfindahl index of the wallet's volume across sports and esports categories: each category's share of the
    # volume, squared and summed. 1.0 is a single category; lower is more spread. not_computed while any
    # category's ...
    concentration: AnalyticNumber


class _AnalyticNumberRequired(TypedDict):
    # computed: a measured value. known_zero: a measured zero. stale: a value past its freshness window.
    # not_computed: an input is unknown. not_applicable: the measure does not apply. unavailable: the source could
    # not be ...
    state: Literal["computed", "known_zero", "not_computed", "not_applicable", "stale", "unavailable", "insufficient_data"] | str
    # Where the value came from, for diagnostics: cache is a stored aggregate, computed a request-time aggregate.
    # Decide on state, not source.
    source: Literal["provider", "insert_time", "cache", "computed"] | str


class AnalyticNumber(_AnalyticNumberRequired, total=False):
    """A computed number with its truth state. value is present when state is computed or known_zero and
    may be present when stale; any other state says why there is no number, never a stand-in zero."""
    value: float
    # When the stored inputs behind the value were written or last confirmed (cache), or the request time
    # (computed). Format: date-time.
    freshness_at: str


class TraderEntryPriceAnalysis(TypedDict):
    """Results by the entry price the wallet paid for the side it held, over its settled sports and esports
    positions with a held entry price. coverage counts the settled positions the buckets leave out, and
    why."""
    # One bucket per price band that has a market, in bucket_order.
    buckets: list[TraderEntryPriceBucket]
    # The bucket with the highest win rate among buckets of at least 3 markets. null when no bucket has 3. The 3
    # counts markets, not decided ones: best_measured_bucket is the pick behind the decided-market floor.
    best_bucket: str | None
    # The bucket with the lowest win rate among buckets of at least 3 markets. null when no bucket has 3. The 3
    # counts markets, not decided ones: worst_measured_bucket is the pick behind the decided-market floor.
    worst_bucket: str | None
    # What the buckets cover (since 2026-11-03, #32671).
    coverage: TraderEntryPriceCoverage
    # Additive (since 2026-11-11, #34355): the bucket with the highest win rate among buckets whose
    # win_rate_status is measured (5 or more decided markets), so one lucky market is never the best range at
    # 100%. The 0xinsider ...
    best_measured_bucket: str | None
    # Additive (since 2026-11-11, #34355): the bucket with the lowest win rate among buckets whose win_rate_status
    # is measured. Equal to best_measured_bucket when one bucket is measured. null exactly when
    # best_measured_bucket ...
    worst_measured_bucket: str | None


class TraderEntryPriceBucket(TypedDict):
    """One entry-price band. Each measure is an analytic value: read state before value."""
    # The band: $0.00-$0.19 (any price below $0.20, sub-cent fills included), $0.20-$0.39, $0.40-$0.59,
    # $0.60-$0.79 or $0.80-$0.99. Until 2026-11-03 the first band was $0.01-$0.19 and sub-cent fills had no bucket
    # (#32671).
    bucket: str
    # Display position, 0 first, from the lowest price up.
    bucket_order: int
    # Markets in the band.
    markets: AnalyticInteger
    # Of those, the markets that made money.
    wins: AnalyticInteger
    # wins over decided markets (a nonzero P&L), as a percentage 0-100.
    win_rate: AnalyticNumber
    # Realized P&L of the band's markets, USD.
    total_pnl: AnalyticNumber
    # Mean realized P&L of a market in the band, USD.
    avg_pnl: AnalyticNumber
    # Additive (since 2026-11-11, #34355): the band's markets with a nonzero P&L, win_rate's divisor. Present on
    # every band.
    markets_decided: int
    # Additive (since 2026-11-11, #34355): measured from 5 decided markets (markets_decided), not_enough_data
    # below, the floor the 0xinsider profile applies before it shows a band's win rate, so one lucky market never
    # reads ...
    win_rate_status: Literal["measured", "not_enough_data"] | str


class _AnalyticIntegerRequired(TypedDict):
    state: Literal["computed", "known_zero", "not_computed", "not_applicable", "stale", "unavailable", "insufficient_data"] | str
    source: Literal["provider", "insert_time", "cache", "computed"] | str


class AnalyticInteger(_AnalyticIntegerRequired, total=False):
    """A computed count with its truth state; the same envelope as AnalyticNumber."""
    value: int
    # Format: date-time.
    freshness_at: str


class TraderEntryPriceCoverage(TypedDict):
    """The settled sports and esports positions the entry-price section reads. The buckets' markets plus
    every unbucketed row's are settled_markets, and their realized P&L sums to settled_pnl. settled_pnl
    adds up the wallet's per-market realized P&L, so it differs from pnl.in_scope.realized_pnl, which is
    Polymarket's published sports and esports P&L with a share of the wallet's rebates."""
    # Settled sports and esports positions: bucketed_markets plus every unbucketed row's markets.
    settled_markets: int
    # Realized P&L of those positions, USD.
    settled_pnl: float
    # Positions in a bucket: the sum of buckets[].markets.
    bucketed_markets: int
    # Realized P&L of the bucketed positions, USD: the sum of buckets[].total_pnl.
    bucketed_pnl: float
    # The settled positions the buckets leave out: one row for each reason that has a position, ordered by reason.
    # Empty when the buckets hold every settled position.
    unbucketed: list[TraderEntryPriceUnbucketed]


class TraderEntryPriceUnbucketed(TypedDict):
    """Settled positions with no entry-price bucket, for one reason."""
    # two_sided: both outcomes bought at a price, a hedged book with no single side. held_side_unpriced: one
    # outcome has a recorded price, but the wallet's remaining shares are on the other. no_entry_price: no outcome
    # has a ...
    reason: Literal["two_sided", "held_side_unpriced", "no_entry_price", "freshness_unknown"] | str
    # Positions left out for this reason.
    markets: int
    # Their realized P&L, USD.
    total_pnl: float


class CategoryNumbers(TypedDict):
    """Whether a wallet's category figures take its latest settlements (#36089). The figures are updated
    from a queue as the wallet's markets settle. state is behind when an update for this wallet has
    waited over an hour, because the whole queue is behind or because the wallet's own updates wait
    until its settled record is complete; the figures then stay served, and as_of says when the oldest
    waiting update was queued. Read from a check the server runs about every three minutes, never on the
    request."""
    # When the oldest waiting update for this wallet was queued, UTC: the figures take nothing newer than about
    # this instant. null unless state is behind. Format: date-time.
    as_of: str | None
    # current: no update of this wallet's category figures has waited over an hour. behind: one has, since as_of.
    # unknown: the check has no result from the last 375 seconds, so the figures are neither confirmed current nor
    # ...
    state: Literal["current", "behind", "unknown"] | str


class GetTraderGradeAtResponse(TypedDict):
    object: Literal["trader_grade_at"]
    data: TraderGradeAt
    meta: ResponseMeta


class TraderGradeAt(TypedDict):
    # Prefixed trader id (trd_<wallet>).
    id: str
    # Resolved wallet address, lowercased.
    address: str
    # Requested event or decision time. Format: date-time.
    as_of: str
    # graded has a proven grade; ungraded is a proven null grade; unknown has no valid historical observation.
    status: Literal["graded", "ungraded", "unknown"] | str
    # Grade only when status is graded; null otherwise.
    grade: Literal["S", "A", "B", "C", "D", "F", None] | str | None
    # First proven visibility instant for this trader. Null when no observation exists. Earlier times remain
    # unknown. Format: date-time.
    available_from: str | None
    # Proof row when status is graded or ungraded. Null when history is unknown.
    observation: TraderGradeAtObservation | None


class TraderGradeAtObservation(TypedDict):
    """Proof row when status is graded or ungraded. Null when history is unknown."""
    # Immutable grade_forward_history observation id. Format: int64.
    id: int
    # Previous immutable observation id when retained. A later grade change supersedes that observation but never
    # erases it; this link does not assert why the grade changed. Format: int64.
    previous_observation_id: int | None
    # Lower bound: the grade writer had started the transition at this instant. Format: date-time.
    observed_at: str
    # Upper bound: a later snapshot confirmed the observation was committed. This is not an exact commit
    # timestamp. Format: date-time.
    published_by: str
    # Writer-proven model family, such as grading. Null when unknown.
    model_version: str | None
    # Exact writer build SHA when recorded. Null on old and non-model observations.
    model_build_sha: str | None
    # Database-clock upper bound on when the grading pass read its cohort inputs. Not the event time or source
    # freshness of every input; null when unknown. Format: date-time.
    source_observed_by: str | None


class ListTradersGradeAtResponse(TypedDict):
    object: Literal["list"]
    # The wallets, in a stable internal order.
    data: list[ListTradersGradeAtResponseDataItem]
    # True when more wallets may follow: send next_cursor for them. A page can hold fewer than limit wallets, even
    # none, while this is true.
    has_more: bool
    # Opaque tga_v1_ cursor for the next page; null when has_more is false.
    next_cursor: str | None
    # The instant read. Format: date-time.
    as_of: str
    # The worst grade listed.
    min_grade: Literal["S", "A", "B"] | str
    # recorded when as_of is at or after available_from; unknown before it, when data is empty because the set is
    # not known.
    status: Literal["recorded", "unknown"] | str
    # The first instant the record names the whole set; null while recording of the set has not finished. Format:
    # date-time.
    available_from: str | None
    meta: ResponseMeta


class ListTradersGradeAtResponseDataItem(TypedDict):
    # The wallet address, lowercase.
    address: str
    # The grade visible at as_of; null when status is unknown.
    grade: Literal["S", "A", "B"] | str | None
    # The trd_-prefixed trader id of the wallet.
    id: str
    # The grade observation visible at as_of, as GET /api/v1/trader/{address}/grade-at returns it; null when
    # status is unknown.
    observation: ListTradersGradeAtResponseDataItemObservation1 | None
    # graded: the grade was visibly recorded at as_of. unknown: a grade change was in flight at as_of and one of
    # the listed grades is among those it could have held.
    status: Literal["graded", "unknown"] | str


class ListTradersGradeAtResponseDataItemObservation1(TypedDict):
    # The immutable observation id.
    id: int
    # Lower bound: the grade writer had begun the transition at this instant. Format: date-time.
    observed_at: str
    # Upper bound: a later read confirmed the observation was committed by this instant. Format: date-time.
    published_by: str


class GetTraderClvResponse(TypedDict):
    object: Literal["trader_clv"]
    data: TraderClv
    meta: ResponseMeta


_TraderClvFields = TypedDict("_TraderClvFields", {
    # Wallet address, lowercase.
    "address": "str",
    # The CLV definition, clv@v1, each trade's clv.basis_version.
    "basis_version": "str",
    # The category filter as sent, or null.
    "category": "str | None",
    # The window's trades that carry no CLV, by clv.status.
    "excluded": "TraderClvExcluded",
    # Window start, inclusive. Format: date-time.
    "from": "str",
    # trd_-prefixed trader id.
    "id": "str",
    # Large trades in the window, every status.
    "large_trades": "int",
    # Figures over the trades whose clv.status is measured.
    "measured": "TraderClvMeasured",
    # Size floor in USDC, as /large-trades/history reads it.
    "min_size": "float",
    # Window end, exclusive. Format: date-time.
    "to": "str",
}, total=True)

class TraderClv(_TraderClvFields):
    """Closing line value over one wallet's large trades in a window (#32517)."""


class TraderClvExcluded(TypedDict):
    """The window's trades that carry no CLV, by clv.status."""
    in_play: int
    pending: int
    unavailable: int


class TraderClvMeasured(TypedDict):
    """Figures over the trades whose clv.status is measured."""
    # Normal 95% interval on market_mean_clv_cents from the markets' sample deviation, as low and high. null below
    # two markets.
    market_ci95_cents: TraderClvMeasuredMarketCi95Cents1 | None
    # Mean over markets of each market's mean clv_cents. null with no measured trade.
    market_mean_clv_cents: float | None
    # Distinct markets among them.
    markets: int
    # Plain mean of clv_cents. null with no measured trade.
    mean_clv_cents: float | None
    # Share of measured trades with clv_cents > 0, 0 to 1. null with no measured trade.
    share_beat_close: float | None
    # Their summed size in USDC.
    size_usd: float
    # Mean of clv_cents weighted by each trade's size_usd. null with no measured trade.
    stake_weighted_clv_cents: float | None
    # Large trades with clv.status measured.
    trades: int


class TraderClvMeasuredMarketCi95Cents1(TypedDict):
    high: float
    low: float


class GetTraderCopyTestResponse(TypedDict):
    object: Literal["trader_copy_test"]
    data: TraderCopyTest
    meta: ResponseMeta


class _TraderCopyTestRequired(TypedDict):
    address: str
    buys: TraderCopyTestBuys
    coverage_from: str
    edge_points: TraderCopyTestEdgePoints
    examples: list[TraderCopyTestExamplesItem]
    filters: TraderCopyTestFilters
    id: str
    interval_95: TraderCopyTestInterval95
    min_buys: int
    status: Literal["measured", "not_enough_buys", "no_coverage", "unknown_wallet"] | str
    window: TraderCopyTestWindow
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class TraderCopyTest(_TraderCopyTestRequired, total=False):
    """Prospective follower copy test over one wallet's large buys (#37269)."""
    execution_mode: LeaderboardExecutionMode
    grade: Literal["S", "A", "B", "C", "D", "F"] | str
    username: str


class TraderCopyTestBuys(TypedDict):
    settled: int
    settled_50_50: int
    settled_with_follow_quote: TraderCopyTestBuysSettledWithFollowQuote
    total: int
    with_follow_quote: TraderCopyTestBuysSettledWithFollowQuote


_TraderCopyTestBuysSettledWithFollowQuoteFields = TypedDict("_TraderCopyTestBuysSettledWithFollowQuoteFields", {
    "60": "int",
    "300": "int",
}, total=True)

class TraderCopyTestBuysSettledWithFollowQuote(_TraderCopyTestBuysSettledWithFollowQuoteFields):
    pass


class _TraderCopyTestEdgePointsRequired(TypedDict):
    at_wallet_price: float | None


class TraderCopyTestEdgePoints(_TraderCopyTestEdgePointsRequired, total=False):
    follower_300s_ask: float
    follower_300s_ask_after_fee: float
    follower_60s_ask: float
    follower_60s_ask_after_fee: float


class _TraderCopyTestExamplesItemRequired(TypedDict):
    market: str
    outcome: str
    pre_kickoff: bool | None
    price_300s: float | None
    price_60s: float | None
    settled: float | None
    # Format: date-time.
    traded_at: str
    wallet_price: float


class TraderCopyTestExamplesItem(_TraderCopyTestExamplesItemRequired, total=False):
    event_slug: str
    fee_rate: float


class _LeaderboardExecutionModeRequired(TypedDict):
    mode: ExecutionModeKind
    # Settled $20+ sample markets backing this classification in the board's scope (at least 5).
    resolved_markets: int
    # Share of resolved_markets where the wallet bought shares on both outcomes, 0-1, rounded to 4 decimal places.
    two_sided_share: float


class LeaderboardExecutionMode(_LeaderboardExecutionModeRequired, total=False):
    """Compact execution-mode classification on leaderboard rows (#37269, #38061), computed from the same
    settled $20+ sample rules as TraderExecutionMode (#37253). Covers all sports and esports on
    /api/v1/leaderboard and /api/v1/leaderboard/trending, and the requested sport (or league when league
    is set) on /api/v1/leaderboard/sports/{sport}. Present from 5 resolved sample markets in scope;
    omitted below 5."""
    # Share of one-sided calibration sample markets whose last fill preceded kickoff, 0-1, rounded to 4 decimal
    # places. Omitted when the wallet has 0 one-sided calibration sample markets.
    pregame_share: float


class TraderCopyTestFilters(TypedDict):
    category: str | None
    delay: int | None
    phase: Literal["all", "pregame", "in_play"] | str
    side_rule: Literal["all_buys", "first_buy_per_market"] | str


class TraderCopyTestInterval95(TypedDict, total=False):
    follower_300s_ask_after_fee: list[float]
    follower_60s_ask_after_fee: list[float]


_TraderCopyTestWindowFields = TypedDict("_TraderCopyTestWindowFields", {
    "from": "str",
    "preset": "Literal[\"7d\", \"30d\", \"90d\"] | str",
    "to": "str",
}, total=True)

class TraderCopyTestWindow(_TraderCopyTestWindowFields):
    pass


class _GetTraderMarketsResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[GetTraderMarketsResponseDataItem]
    meta: ResponseMeta
    has_more: bool


class GetTraderMarketsResponse(_GetTraderMarketsResponseRequired, total=False):
    next_cursor: str
    total: int


class GetTraderMarketsResponseDataItem(TypedDict):
    category: str | None
    condition_id: str
    cost: ExactDecimal | None
    # Format: date-time.
    last_trade_at: str | None
    realized_pnl: ExactDecimal | None
    # Format: date-time.
    resolved_at: str | None
    status: str
    title: str | None
    realized_pnl_unavailable_reason: Literal["provider_zero_after_redeem"] | None


class GetTraderContextResponse(TypedDict):
    object: Literal["trader_context"]
    data: TraderContext
    meta: ResponseMeta


class _TraderContextRequired(TypedDict):
    trader: Trader
    # RFC3339 freshness of the OPEN-position-level data: when a position_summary is present this mirrors its as_of
    # byte-for-byte (latest /positions snapshot, else last completed sync) -- the open-position freshness clock,
    # ...
    data_as_of: str | None
    # Human-readable statement of the point-in-time snapshot semantics (data_as_of is the open-position clock --
    # the latest /positions snapshot, else the last completed sync; the snapshot advances only open positions, so
    # ...
    freshness_note: str


class TraderContext(_TraderContextRequired, total=False):
    # Aggregate position and P&L coverage for the trader, over its synced markets. markets_open, unrealized_mtm
    # and cost_basis_locked cover the open positions on sports and esports markets, each market judged when the
    # summary ...
    position_summary: TraderContextPositionSummary


class TraderContextPositionSummary(TypedDict):
    """Aggregate position and P&L coverage for the trader, over its synced markets. markets_open,
    unrealized_mtm and cost_basis_locked cover the open positions on sports and esports markets, each
    market judged when the summary is read (#32119). markets_synced, markets_resolved and the resolved
    win figures count every stored market: since 2026-10-27 (#29366) those are mostly sports and esports
    markets, but a market that moved out of sports and esports, or one stored before its category was
    known, stays in them, and sync_coverage counts every category on both sides. markets_total,
    total_realized_pnl ..."""
    # Polymarket's count of the markets the wallet traded, every category, when known; null when the provider
    # total is unavailable.
    markets_total: int | None
    # Markets with locally synced position rows.
    markets_synced: int
    # Markets outside sports and esports that the wallet traded and whose synced rows 0xinsider deleted, counted
    # when they were deleted (from 2026-10-27, #29366); 0 when none were. Not in markets_synced or any other count
    # ...
    markets_pruned: int
    # Markets outside sports and esports that the wallet first traded since 2026-10-26, which 0xinsider does not
    # store, counted as the wallet syncs (#30165); 0 when none are. Not in markets_synced, markets_pruned or any
    # other ...
    markets_unstored: int
    # Combo markets the wallet traded, as maker or taker, counted from the combo fills 0xinsider indexes from the
    # chain (#30218); 0 when it traded none. Polymarket counts each combo as one market in markets_total, and no
    # ...
    markets_combo: int
    # Synced markets the wallet has settled: it closed its position by selling out, or the market resolved. Its
    # P&L there is final.
    markets_resolved: int
    # Synced sports and esports markets still open with residual value (open positions with current value > 0); a
    # stored market of another category is left out (#32119).
    markets_open: int
    # markets_synced plus markets_pruned plus markets_unstored plus markets_combo, divided by markets_total when
    # the provider total is known (capped at 1.0); 0.0-1.0. Both sides count every category: no Polymarket count
    # of a ...
    sync_coverage: float
    # Native net realized P&L (USD) over every Polymarket market of the wallet, including credited rebates, minus
    # the stored realized component of synced open positions with positive current value. Rebates are credited to
    # the ...
    synced_realized_pnl: float
    # Native net realized P&L (USD) over every Polymarket market of the wallet, including credited rebates, read
    # directly from the accounting snapshot. For the sports and esports figure read
    # trader.pnl.in_scope.realized_pnl. ...
    total_realized_pnl: float
    # Mark-to-market unrealized P&L (USD) on open positions in synced sports and esports markets (#32119):
    # Polymarket's cashPnl summed over the positions still held, without the realized P&L of partial sells. The
    # same figure ...
    unrealized_mtm: float
    # Cost basis (USD) currently tied up in open positions in synced sports and esports markets (#32119).
    cost_basis_locked: float
    # Win rate as a percentage (0-100): resolved_wins over resolved_decided. A settled market that closed at
    # exactly zero realized P&L (a void, a refund, a fully hedged position) is neither a win nor a loss and is not
    # in the ...
    resolved_win_rate: float | None
    # Settled markets that closed at positive realized P&L: the win-rate numerator. Additive; null only on a
    # summary cached before the field existed.
    resolved_wins: int | None
    # Settled markets that closed at a non-zero realized P&L: the win-rate denominator. At most markets_resolved;
    # the difference is markets settled at exactly zero or with an unknown P&L. Additive; null only on a summary
    # ...
    resolved_decided: int | None
    # RFC3339 freshness of the served OPEN-position data: the trader's latest /positions snapshot, else the last
    # completed sync. The snapshot advances ONLY open positions, so read this as the open-position freshness clock
    # -- ...
    as_of: str | None
    realized_pnl_unavailable_legs: int


class _BatchGetTradersBodyRequired(TypedDict):
    # Trader identities to resolve in input order.
    traders: list[str]


class BatchGetTradersBody(_BatchGetTradersBodyRequired, total=False):
    # Shared expand flags applied to every trader item. breakdowns is refused with 400 (param expand): it computes
    # on the read per wallet, so GET /api/v1/trader/{address} serves it one wallet at a time.
    expand: list[Literal["strategy", "categories", "quant_metrics", "trust"]]


class BatchGetTradersResponse(TypedDict):
    object: Literal["trader_batch"]
    data: list[BatchTraderItem]
    meta: BatchResponseMeta


class _BatchTraderItemRequired(TypedDict):
    # Zero-based request index. Duplicate inputs keep separate result rows.
    index: int
    input: str
    status: Literal["ok", "error"] | str


class BatchTraderItem(_BatchTraderItemRequired, total=False):
    data: Trader
    error: ApiErrorBody


class _ApiErrorBodyRequired(TypedDict):
    # FROZEN: an existing value never changes meaning. request_timeout (408, #16146) was added the way
    # insufficient_scope was: the handler did not answer inside the server's 30-second timeout. Retry-After and
    # retry_at ride on ...
    code: Literal["bad_request", "invalid_api_key", "subscription_required", "forbidden", "insufficient_scope", "not_found", "account_locked", "rate_limited", "rate_limit_unavailable", "internal_error", "request_timeout", "endpoint_retired"] | str
    message: str


class ApiErrorBody(_ApiErrorBodyRequired, total=False):
    doc_url: str
    param: str
    # The recommended next retry instant (RFC3339). Present on every retryable error (reason=pick_not_released,
    # code=rate_limited including reason=monthly_quota_exceeded, code=rate_limit_unavailable, ...
    retry_at: str
    freshness: FreshnessFailure
    # Where a person clears this 402 (#32592): pays the overdue invoice (reason payment_overdue) or subscribes or
    # reactivates Pro or Max (reason subscription_inactive). Present on every 402 subscription_required, omitted
    # on ...
    billing_url: str
    # ADDITIVE (#7209). The specific, actionable cause behind `code`, when there is one more specific than the
    # code itself. `code` keeps its published values, so existing clients are unaffected; new clients branch on
    # ...
    reason: Literal["cursor_expired", "unknown_endpoint", "pick_not_released", "trader_not_tracked", "market_out_of_scope", "fill_history_too_large", "kickoff_roster_pending", "kickoff_roster_not_captured", "read_model_warming", "database_unavailable", "request_accounting_unavailable", "idempotency_in_progress", "webhook_delivery_in_progress", "webhook_secret_rotation_not_prepared", "webhook_secret_rotation_overlap_active", "sandbox_api_key", "api_key_in_query", "subscription_inactive", "payment_overdue", "monthly_quota_exceeded", "invalid_query", "unknown_query_parameter", "invalid_path", "invalid_body", "unsupported_media_type", "payload_too_large", "method_not_allowed", "ip_rate_limited", "ip_throttled", "cold_read_limited", "export_expired", "freshness_ceiling_unsatisfied", "max_plan_required", "endpoint_retired"] | str


class _FreshnessFailureRequired(TypedDict):
    # The caller's requested whole-response freshness ceiling in seconds. Format: int64.
    max_age_s: int
    # The trader body's whole-response data-quality status. Only fresh or stale can satisfy max_age_s: the ceiling
    # replaces each writer's own budget, so a stale body inside it is answered.
    data_quality_status: Literal["fresh", "stale", "partial", "unknown", "untracked", "unavailable"] | str


class FreshnessFailure(_FreshnessFailureRequired, total=False):
    # Age in seconds of the oldest stored data_quality.as_of clock, when one is available. Format: int64.
    actual_age_s: int
    # The oldest stored data-quality clock used to calculate actual_age_s, when one is available. Format: date-
    # time.
    as_of: str


class BatchResponseMeta(TypedDict):
    # Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    # accounting row and its log lines.
    request_id: str
    cached: bool
    total_items: int
    successful_items: int
    failed_items: int
    # Number of batch item units reserved before execution.
    request_cost: int
    rate_limit: BatchRateLimitMeta


class BatchRateLimitMeta(TypedDict):
    basis: Literal["batch_items_per_minute"]
    # The batch item budget per minute for the caller's plan: 2500 item units on Pro, 10000 on Max. The same
    # number X-Batch-RateLimit-Limit reports.
    limit: int
    remaining: int
    # Unix timestamp when the batch item window resets.
    reset: int


class _GetPositionTimelineResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[PositionTimelineEvent]
    has_more: bool
    meta: ResponseMeta


class GetPositionTimelineResponse(_GetPositionTimelineResponseRequired, total=False):
    next_cursor: str
    # Total matching rows when the read model exposes a count; the key is absent when it does not.
    total: int


class PositionTimelineEvent(TypedDict):
    # Opaque fill id (fill_...). Responses before #33245 carried pe_... ids, which no longer match.
    id: str
    # ISO 8601 timestamp of the on-chain fill. Format: date-time.
    event_timestamp: str
    # The wallet's own side of this fill: buy or sell.
    action: Literal["buy", "sell"] | str
    outcome_side: Literal["yes", "no"] | str
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for this outcome; null when unavailable
    # (e.g. unsynced markets).
    token_id: str | None
    # Signed share delta (+ on buy, − on sell).
    amount_delta: float
    # Fill price in USDC per share, in [0,1].
    price: float
    # Positive USDC notional of the fill.
    usdc_notional: float
    # Polygon transaction hash of the fill, from the large-trade alert recorded for it. null for a fill with no
    # such alert: the fill ledger stores no transaction hash (#33245).
    tx_hash: str | None
    # Cumulative signed stored-fill amount for this outcome after this fill, including older pages. Stable across
    # limits/cursors for unchanged source history. Excludes split, merge, redemption and neg-risk activity; not
    # ...
    running_amount: float
    # Cumulative buy-weighted average of stored fills for this outcome, including older pages; not provider
    # current-position avgPrice. Sells do not change this value. 0 when no stored buys have occurred yet.
    running_avg_price: float
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class GetTraderCategoryRecordsResponse(TypedDict):
    object: Literal["trader_category_records"]
    data: TraderCategoryRecords
    meta: ResponseMeta


class TraderCategoryRecords(TypedDict):
    # Prefixed trader id (trd_<wallet>).
    id: str
    # Resolved wallet address, lowercased.
    address: str
    # Which sample the counts come from: every settled market in the category, at any position size.
    # category_strengths on the trader endpoint reads the floored calibration sample instead, so the two differ in
    # both ...
    basis: Literal["settled_markets_all_sizes"]
    # Decided markets a category needs before win_rate is served. Published so a caller can apply its own sample
    # rule to the raw counts.
    min_decided_for_win_rate: int
    # When the served records were last rebuilt (RFC3339, Z): the newest stamp among every row served, game and
    # scope rows included, which the daily rebuild, or the recount about an hour after a settlement, writes in one
    # ...
    computed_at: str | None
    # One entry per canonical category with at least one decided market, ordered by decided descending then
    # category. A category with no decided market is omitted. The Esports entry carries its per-game records in
    # games, and ...
    records: list[TraderCategoryRecord]


class _TraderCategoryRecordRequired(TypedDict):
    # Canonical category bucket, for example Soccer, Esports, Tennis. Esports is one bucket, and the Esports
    # record carries its per-game records in games. Every record carries its per-scope records (esports titles,
    # soccer ...
    category: str
    # Markets in this category the wallet closed with a profit.
    wins: int
    # Markets it closed with a profit or a loss. A market that resolved at exactly zero P&L is in neither count,
    # so this is not the wallet's market count in the category.
    decided: int
    # wins / decided in [0,1], truncated to four decimals. Null when status is not_enough_data.
    win_rate: float | None
    # measured: decided cleared min_decided_for_win_rate and win_rate carries the rate. not_enough_data: the
    # counts are real but the sample is under the floor, so no percent is published. A failed read is an error
    # response, ...
    status: Literal["measured", "not_enough_data"] | str


class TraderCategoryRecord(_TraderCategoryRecordRequired, total=False):
    # The wallet's record per esports title, busiest first. Present only on the Esports record, and only when the
    # wallet has a settled market in at least one title; absent on every other category and on an Esports record
    # ...
    games: list[TraderEsportsGameRecord]
    # The wallet's record per scope of this category, busiest first: each esports title on the Esports record,
    # each soccer league on the Soccer record (UEFA Champions League, LaLiga, Premier League, ...), and each
    # registered ...
    scopes: list[TraderCategoryScopeRecord]


class TraderEsportsGameRecord(TypedDict):
    # The game, by the same name every holder chip carries in category_win_rate_game: LoL, CS2, Dota 2, Valorant,
    # Call of Duty, Honor of Kings, Mobile Legends: Bang Bang, Overwatch, Rainbow Six Siege, Rocket League or ...
    game: str
    # The Polymarket series slug the record is keyed on: league-of-legends, counter-strike, dota-2, valorant,
    # call-of-duty, honor-of-kings, mobile-legends-bang-bang, overwatch, rainbow-six-siege, rocket-league or
    # starcraft-2. ...
    series_slug: str
    # Markets in this game the wallet closed with a profit.
    wins: int
    # Markets in this game it closed with a profit or a loss. A subset of the parent Esports record's decided: the
    # two are read from the same rebuild.
    decided: int
    # wins / decided in [0,1], truncated to four decimals. Null when status is not_enough_data.
    win_rate: float | None
    # The same rule as the parent record: measured when decided cleared min_decided_for_win_rate, not_enough_data
    # when the counts are real but the sample is under the floor. A chip on a market in this game shows this row's
    # ...
    status: Literal["measured", "not_enough_data"] | str


class TraderCategoryScopeRecord(TypedDict):
    # The stable key the scope's record is stored under: an esports series slug (league-of-legends, counter-
    # strike), a soccer league's season-stripped series stem (ucl, la-liga, premier-league), or another sport's
    # league stem ...
    scope_key: str
    # The scope's name as Pick of the Day and every holder chip print it in category_win_rate_game: LoL, CS2, UEFA
    # Champions League, LaLiga, NBA. Match a chip to this row by string equality.
    display_name: str
    # Markets in this scope the wallet closed with a profit.
    wins: int
    # Markets in this scope it closed with a profit or a loss. A subset of the parent record's decided: the two
    # are read from the same rebuild.
    decided: int
    # wins / decided in [0,1], truncated to four decimals. Null when status is not_enough_data.
    win_rate: float | None
    # The same rule as the parent record: measured when decided cleared min_decided_for_win_rate, not_enough_data
    # when the counts are real but the sample is under the floor. A chip on a market in this scope shows this
    # row's ...
    status: Literal["measured", "not_enough_data"] | str


class GetTraderPnlResponse(TypedDict):
    object: Literal["trader_pnl"]
    data: TraderPnl
    meta: ResponseMeta


class _ListPropsResponseRequired(TypedDict):
    # Format: date-time.
    as_of: str
    data: list[ListPropsResponseDataItem]
    has_more: bool
    league: str
    meta: ResponseMeta
    object: str
    coverage: ListPropsResponseCoverage


class ListPropsResponse(_ListPropsResponseRequired, total=False):
    next_cursor: str


class ListPropsResponseDataItem(TypedDict):
    competitors: list[str]
    condition_id: str
    event_slug: str
    id: str
    league: str
    line: float | None
    outcomes: list[ListPropsResponseDataItemOutcomesItem]
    player: ListPropsResponseDataItemPlayer | None
    # Format: date-time.
    starts_at: str | None
    stat: str
    status: str
    title: str | None
    game_event_slug: str
    group_item_title: str | None
    player_unavailable_reason: Literal["missing_provider_title"] | None
    # Format: date-time.
    resolved_at: str | None
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class _ListPropsResponseDataItemOutcomesItemRequired(TypedDict):
    index: int


class ListPropsResponseDataItemOutcomesItem(_ListPropsResponseDataItemOutcomesItemRequired, total=False):
    label: str
    token_id: str
    quote: ListPropsResponseDataItemOutcomesItemQuote


class ListPropsResponseDataItemOutcomesItemQuote(TypedDict):
    best_ask: float | None
    best_bid: float | None
    # Format: date-time.
    book_observed_at: str | None
    book_unavailable_reason: Literal["cache_miss", "stream_capacity", "not_streamed", "no_orderbook", "missing_provider_token_id", "cache_unavailable"] | str | None
    price: float | None
    price_basis: Literal["midpoint", "last_trade"] | str | None
    # Format: date-time.
    price_observed_at: str | None
    status: Literal["observed", "no_orderbook", "unavailable"] | str
    book_source: Literal["clob_stream", "clob_rest"] | str | None
    book_depth_within_2c: ListPropsResponseDataItemOutcomesItemQuoteBookDepthWithin2c1 | None


class ListPropsResponseDataItemOutcomesItemQuoteBookDepthWithin2c1(TypedDict):
    ask_usd: float
    bid_usd: float


class ListPropsResponseDataItemPlayer(TypedDict):
    name: str


class ListPropsResponseCoverage(TypedDict):
    sources_unavailable: list[str]
    rows_without_book: int | None


class GetFairPriceResponse(TypedDict):
    object: Literal["fair_price"]
    data: FairPrice
    meta: ResponseMeta


class FairPrice(TypedDict):
    """One game outcome's Polymarket fair price, with the checks that say whether it is fit to price a bet
    against."""
    # ok: two-sided, within max_spread_c, at or above min_book_usd_within_2c where the depth is known, confirmed
    # current within 60 seconds. closed: the market closed or resolved, so there is no price to take. unavailable:
    # no ...
    status: Literal["ok", "wide_spread", "thin_book", "stale_quote", "closed", "unavailable"] | str
    # Set exactly when status is unavailable. cache_miss: the cache holds no book for the outcome yet, and this
    # read starts its live book, so a read a few seconds later may answer. cache_unavailable: the book cache could
    # not ...
    unavailable_reason: Literal["cache_miss", "cache_unavailable", "stream_capacity", "no_orderbook", "missing_provider_token_id", "one_sided_book", "empty_book", "other_outcome_unavailable"] | str | None
    # Every check the quote failed, in status order; empty when none did. wide_spread: the spread is above
    # max_spread_c. thin_book: a side holds less than min_book_usd_within_2c within 2 cents of the midpoint.
    # stale_quote: ...
    failed_checks: list[Literal["wide_spread", "thin_book", "stale_quote"] | str]
    # The market's condition id.
    condition_id: str
    # The market's own event: the game's slug, or a child event's (a soccer game's spreads and totals sit under
    # its -more-markets event). game.event_slug is always the game's.
    event_slug: str
    # moneyline, spread or total; null for another market type, priced by condition_id.
    market_type: Literal["moneyline", "spread", "total"] | str | None
    # The provider's sportsMarketType, verbatim: moneyline, spreads, totals or another type.
    sports_market_type: str | None
    # The provider's per-market display name, for example Albania on a 1X2 leg.
    title: str | None
    # The outcome's own handicap on a spread (-3.5), the total on a total (222.5); null on a moneyline.
    line: float | None
    # Whether the market is a leg of a soccer 1X2 game: fair.prob is then normalised over the three legs' Yes
    # midpoints.
    three_way: bool
    # The priced outcome.
    outcome: FairPriceOutcome
    # The outcome's cached top of book.
    quote: FairPriceQuote
    # The taker fee a buy at quote.best_ask pays: fee per share = rate x (p x (1 - p))^exponent, with p the ask.
    fee: FairPriceFee
    # The fair probability and the odds it implies.
    fair: FairPriceFair
    # The game the market belongs to.
    game: FairPriceGame
    # The limits this answer was checked against.
    thresholds: FairPriceThresholds
    # When this answer was read. Format: date-time.
    as_of: str
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class FairPriceOutcome(TypedDict):
    """The priced outcome."""
    # The provider's outcome index, 0 or 1.
    index: int
    # The provider's outcome label: Commanders, Over, or Yes on a 1X2 leg.
    label: str | None
    # The outcome's CLOB token id, a decimal string; null when the provider has none.
    token_id: str | None


class FairPriceQuote(TypedDict):
    """The outcome's cached top of book."""
    # The outcome's best bid, 0 to 1; null when the book holds no bids.
    best_bid: float | None
    # The outcome's best ask, 0 to 1; null when the book holds no asks.
    best_ask: float | None
    # (best_bid + best_ask) / 2; null without both sides.
    mid: float | None
    # best_ask less best_bid, in cents, to a hundredth of a cent; null without both sides.
    spread_c: float | None
    # USD resting within 2 cents of the midpoint on each side; null when the cache holds none, which is unknown,
    # never 0, and fails no check.
    book_depth_within_2c: FairPriceQuoteBookDepthWithin2c1 | None
    # When best_bid or best_ask last changed: the CLOB frame, or CLOB books read, behind them. A quiet book keeps
    # it for as long as it stands. Format: date-time.
    observed_at: str | None
    # Seconds from observed_at to as_of: how long the bid and ask have stood. stale_quote reads
    # confirmed_age_seconds instead.
    age_seconds: float | None
    # The last instant the book is known to have been current: observed_at, or later when the live CLOB stream has
    # since confirmed the unchanged book still matched. A dropped or stalled stream, a book the stream stopped ...
    confirmed_at: str | None
    # Seconds from confirmed_at to as_of. Above 60 fails stale_quote.
    confirmed_age_seconds: float | None
    # Who read the book: the CLOB stream or a CLOB REST read.
    source: Literal["clob_stream", "clob_rest"] | str | None


class FairPriceQuoteBookDepthWithin2c1(TypedDict):
    # USD resting on bids at or above the midpoint less 0.02: each level's price times size.
    bid_usd: float
    # USD resting on asks at or below the midpoint plus 0.02: each level's price times size.
    ask_usd: float


class FairPriceFee(TypedDict):
    """The taker fee a buy at quote.best_ask pays: fee per share = rate x (p x (1 - p))^exponent, with p
    the ask."""
    # observed: the market's own Gamma fee curve. disabled: the market's Gamma record says it charges no fee.
    # assumed: no record in hand, so the 0.05 sports rate Polymarket's fee page documents, exponent 1. The first
    # read of ...
    basis: Literal["observed", "disabled", "assumed"] | str
    # The taker fee rate; 0 when basis is disabled.
    rate: float
    # The fee curve's exponent.
    exponent: float
    # When the market's Gamma record was read; null when basis is assumed. Format: date-time.
    observed_at: str | None
    # The taker fee per share of a buy at quote.best_ask, in USD; null without an ask.
    taker_fee_per_share: float | None
    # best_ask plus taker_fee_per_share: what one share costs a taker, in USD; null without an ask.
    taker_all_in_ask: float | None


class FairPriceFair(TypedDict):
    """The fair probability and the odds it implies."""
    # The fair probability, 0 to 1: the outcome's midpoint normalised over the market's mutually exclusive
    # outcomes; null without a midpoint.
    prob: float | None
    # The outcome's own midpoint, before normalising.
    prob_mid: float | None
    # 1 / prob: the shortest decimal odds that are not negative expected value at the fair probability.
    decimal_odds: float | None
    # The same price as American odds: (decimal_odds - 1) x 100 when decimal_odds is 2 or more, else -100 /
    # (decimal_odds - 1).
    american_odds: float | None
    # two_way_mid: the outcome's midpoint over the sum of both outcomes' midpoints. three_way_mid: a 1X2 leg's Yes
    # midpoint over the sum of the three Yes midpoints; its No is one less that.
    method: Literal["two_way_mid", "three_way_mid"] | str


class FairPriceGame(TypedDict):
    """The game the market belongs to."""
    # The game's event slug, the key of GET /api/v1/games/{event_slug}.
    event_slug: str
    # The stored kickoff; null when the mirror holds none. Format: date-time.
    start: str | None
    # Whether the kickoff had passed at as_of, so the price may be in play; null when the kickoff is unknown.
    started: bool | None


class FairPriceThresholds(TypedDict):
    """The limits this answer was checked against."""
    # The spread cap, in cents: the request's max_spread_c, default 3.
    max_spread_c: float
    # The depth floor per side, in USD: the request's min_book_usd_within_2c, default 500.
    min_book_usd_within_2c: float
    # The oldest book that still prices, in seconds: 60.
    max_quote_age_seconds: int


class GetFeeQuoteResponse(TypedDict):
    object: Literal["fee_quote"]
    data: FeeQuote
    meta: ResponseMeta


class FeeQuote(TypedDict):
    """One order's Polymarket fee before and after the wallet's rebate tier."""
    # Per share: a buy's cost (price plus the fee, or less a maker's rebate), a sell's proceeds (price less the
    # fee, or plus a maker's rebate). Null when the quote is not ok.
    all_in_price: FeeQuoteAllInPrice1 | None
    # When this answer was read. Format: date-time.
    as_of: str
    # The market's condition id.
    condition_id: str
    # The market's own event: the game's slug, or a child event's.
    event_slug: str
    # The taker fee the fill generates, USD: fee_usd for a taker, and the base of a maker's rebate.
    fee_generated_usd: float | None
    # The fee the order pays per share: the taker fee, 0 for a maker.
    fee_per_share: float | None
    fee_schedule: FeeQuoteFeeSchedule
    # The fee the order pays before any rebate, USD: shares x fee_per_share, unrounded.
    fee_usd: float | None
    # The outcome's handicap on a spread, the total on a total.
    line: float | None
    # moneyline, spread or total; null for another market type.
    market_type: Literal["moneyline", "spread", "total"] | str | None
    # fee_usd - rebate_usd (negative for a maker's rebate); null when rebate_usd is.
    net_fee_usd: float | None
    # The order's size in USD before the fee: as sent, or shares x price.
    notional_usd: float | None
    outcome: FeeQuoteOutcome
    # Null when the quote is not ok.
    price: FeeQuotePrice1 | None
    # v1 (CTF) or v2 (Protocol V2), read from the condition id; the fee formula is the same on both.
    protocol_version: Literal["v1", "v2"] | str
    # The rebate the wallet's tier earns on this order, USD: the taker tier's share of fee_usd, or the maker
    # tier's of fee_generated_usd. Null without a wallet or when its tier is unavailable.
    rebate_usd: float | None
    # taker (pays the fee) or maker (pays none, and may earn a maker rebate), as sent; taker by default.
    role: Literal["taker", "maker"] | str
    # The Polymarket fee and rebate rules the figures apply.
    rules_version: str
    # The order's size in shares: as sent, or notional_usd / price.
    shares: float | None
    # buy or sell, as sent; buy by default.
    side: Literal["buy", "sell"] | str
    # ok: every figure the inputs allow is served. closed: the market closed or resolved, nothing to trade.
    # unavailable: no figure; unavailable_reason says why.
    status: Literal["ok", "closed", "unavailable"] | str
    # The provider's per-market display name.
    title: str | None
    # Set exactly when status is unavailable. fee_schedule_unavailable: no Gamma fee record for the market is in
    # hand, and the quote never assumes a rate. The first quote of a market not read lately starts its Gamma fee
    # read ...
    unavailable_reason: Literal["fee_schedule_unavailable", "cache_miss", "cache_unavailable", "stream_capacity", "no_orderbook", "missing_provider_token_id", "one_sided_book", "empty_book"] | str | None
    # The wallet's taker and maker rebate tiers, read from Polymarket; set when wallet was sent, null otherwise.
    # The address is not echoed.
    wallet: FeeQuoteWallet1 | None
    # The weighted volume the fill adds toward the role's tier, USD; 0 on a fee-free market, null for a taker
    # sell.
    weighted_volume: float | None


class FeeQuoteAllInPrice1(TypedDict):
    # Per share before any rebate: a buy's cost, a sell's proceeds.
    gross: float
    # Per share after the wallet's rebate; null without a wallet tier.
    net: float | None


class FeeQuoteFeeSchedule(TypedDict):
    # observed: the market's own Gamma fee curve. disabled: the market charges no fee. assumed: no record in hand;
    # the quote is then unavailable with fee_schedule_unavailable, and a quote 1 to 2 seconds later usually
    # answers.
    basis: Literal["observed", "disabled", "assumed"] | str
    # The curve's exponent: fee per share = rate x (p x (1 - p))^exponent. Null when basis is assumed.
    exponent: float | None
    # Whether the market charges a taker fee.
    fees_enabled: bool | None
    # When the Gamma record was read; null when basis is assumed. Format: date-time.
    observed_at: str | None
    # The taker fee rate; null when basis is assumed.
    rate: float | None


class FeeQuoteOutcome(TypedDict):
    # The provider's outcome index, 0 or 1.
    index: int
    # The provider's label: Commanders, Over, or Yes on a 1X2 leg.
    label: str | None


class FeeQuotePrice1(TypedDict):
    # For a book price: seconds since the book was last confirmed current (/fair-price's
    # quote.confirmed_age_seconds). Null for request.
    confirmed_age_seconds: float | None
    # For a book price: when the bid or ask last changed. Null for request. Format: date-time.
    observed_at: str | None
    # request: the caller's price. best_ask: a taker buy's or a maker sell's default. best_bid: a taker sell's or
    # a maker buy's default.
    source: Literal["request", "best_ask", "best_bid"] | str
    # The fill price the figures use, 0 to 1.
    value: float


class FeeQuoteWallet1(TypedDict):
    maker_tier: FeeQuoteWallet1MakerTier
    taker_tier: FeeQuoteWallet1TakerTier


class FeeQuoteWallet1MakerTier(TypedDict):
    # None under tier 1, else Tier 1 ... Tier 4; null for a tier number the table does not hold.
    name: str | None
    # The next maker tier up and what reaching it takes; null above Tier 4, or when unavailable.
    next: FeeQuoteNextTier | None
    # When the tier was read from Polymarket. Format: date-time.
    observed_at: str | None
    # The wallet's own share of wv_30d.
    own_wv_30d: float | None
    # rebate_bps / 10,000.
    rebate: float | None
    # The share of the taker fee each maker fill generates, in basis points, as Polymarket reports it (a campaign
    # can replace the standard rate).
    rebate_bps: int | None
    # The UTC day whose fills this tier pays; null with no snapshot row.
    snapshot_date: str | None
    # ok, or unavailable when the tier was not read: unavailable_reason says why.
    status: Literal["ok", "unavailable"] | str
    # Polymarket's maker tier, 0 to 4.
    tier: int | None
    # Set exactly when status is unavailable: pending (the lookup is still running; quote again in 1 to 2
    # seconds), rate_limited (lookups are at their limit; quote again in a few seconds), provider_timeout or
    # provider_error.
    unavailable_reason: Literal["provider_timeout", "provider_error", "pending", "rate_limited"] | str | None
    # 30-day maker weighted volume pooled across the wallet's maker link group, USD.
    wv_30d: float | None


class FeeQuoteNextTier(TypedDict):
    """The next tier up and what reaching it takes."""
    # The taker fees that weighted volume takes at this market's rate (each fee dollar is 1 / rate of weighted
    # volume on the documented curve); null on a fee-free market or another curve.
    fees_needed_at_this_rate: float | None
    # The next tier's name.
    name: str
    # 30-day weighted volume the tier needs, USD.
    wv_30d_needed: float
    # wv_30d_needed less the wallet's wv_30d, never below 0.
    wv_remaining: float


class FeeQuoteWallet1TakerTier(TypedDict):
    # Polymarket's tier_name, verbatim: Tier 0, Gold ... Onyx.
    name: str | None
    # The next tier up and what reaching it takes; null above Onyx, for an unrecognized name, or when unavailable.
    next: FeeQuoteNextTier | None
    # When the tier was read from Polymarket. Format: date-time.
    observed_at: str | None
    # The share of the taker fee returned: the tier's row, 0 for tier 0 or a retired name, null for an
    # unrecognized one.
    rebate: float | None
    # current: Gold to Onyx, the table's rebate. none: Tier 0, no rebate. retired: a name the November 20, 2026
    # change retired (Bronze, Silver) that an older daily snapshot can still return, no rebate. unrecognized: a
    # name ...
    rule: Literal["current", "none", "retired", "unrecognized"] | str | None
    # ok, or unavailable when the tier was not read: unavailable_reason says why.
    status: Literal["ok", "unavailable"] | str
    # Polymarket's tier number; 0 under the first tier or for an unknown address.
    tier: int | None
    # Set exactly when status is unavailable: pending (the lookup is still running; quote again in 1 to 2
    # seconds), rate_limited (lookups are at their limit; quote again in a few seconds), provider_timeout or
    # provider_error.
    unavailable_reason: Literal["provider_timeout", "provider_error", "pending", "rate_limited"] | str | None
    # 30-day taker weighted volume, USD, as Polymarket reports it. The tier is the one that pays even when this
    # sits off its threshold.
    wv_30d: float | None


class _ListPositionsResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[Position]
    # Writer-backed age and coverage for this page; it is part of the representation and the ETag, while transport
    # cache facts remain in meta.
    data_quality: DataQuality
    has_more: bool
    meta: ResponseMeta


class ListPositionsResponse(_ListPositionsResponseRequired, total=False):
    next_cursor: str
    # Total matching rows when the read model exposes a count; the key is absent when it does not.
    total: int
    # Present only with consistency=snapshot. Dates the frozen response rows, not the provider's underlying
    # observations.
    snapshot: ListPositionsResponseSnapshot


class _PositionRequired(TypedDict):
    # Composite prefixed ID `pos_<wallet>:<condition_id>:<outcome_index>`.
    id: str
    # Provider discriminator. Polymarket only.
    platform: Literal["polymarket"]
    # Lowercased proxy wallet address.
    wallet: str
    # Binary outcome side. Non-binary positions are not surfaced on V1.
    side: Literal["YES", "NO"] | str
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for this outcome; null when unavailable
    # (e.g. unsynced markets).
    token_id: str | None
    # Live share count from the wallet_positions mirror.
    shares: float
    # Current mark-to-market value in USD (always non-null on V1; pre-reconcile rows are excluded).
    current_value_usd: float
    # Backend-computed staleness bucket derived from last_reconciled_at.
    freshness: Literal["fresh", "refreshing", "stale", "unknown"] | str
    trader: PositionTrader
    market: PositionMarket


class Position(_PositionRequired, total=False):
    # Volume-weighted entry price for this leg.
    avg_price: float
    initial_value_usd: float
    # Unrealized P&L for the open position (Polymarket `cashPnl`).
    cash_pnl: float
    # Closed-leg P&L rolled up (Polymarket `realizedPnl`).
    realized_pnl: float
    # Additive lossless source atoms for the display-safe position fields. Parse every `value` with decimal-safe
    # arithmetic; never recover exact values from the numeric twins.
    exact: PositionExact
    # Max updated_at across mirror legs for this pair. Format: date-time.
    last_reconciled_at: str


class _PositionExactRequired(TypedDict):
    shares: ExactDecimal
    current_value_usd: ExactDecimal


class PositionExact(_PositionExactRequired, total=False):
    """Lossless position atoms from `wallet_positions`. `shares` and `current_value_usd` are required when
    this object is present; other source values are omitted when the mirror has no verified value."""
    cost_basis_usd: ExactDecimal
    # Exact derived price: `wallet_positions.cost_basis_usd / wallet_positions.shares`.
    avg_price: ExactDecimal
    initial_value_usd: ExactDecimal
    cash_pnl: ExactDecimal
    realized_pnl: ExactDecimal


class _PositionTraderRequired(TypedDict):
    # Prefixed ID (`trd_...`).
    id: str
    address: str
    # Additive (since 2026-11-15, #35479): the wallet's first trade 0xinsider recorded, the same value as
    # trader.first_trade_at on large-trade rows. Null until the wallet has one. Format: date-time.
    first_trade_at: str | None
    # True when first_trade_at is under 30 days old: the rule large-trade rows use and the wallets the site's New
    # wallets view shows, so one wallet gets one answer. False when first_trade_at is null. Until 2026-11-15
    # (#35479) ...
    is_new_wallet: bool
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class PositionTrader(_PositionTraderRequired, total=False):
    username: str
    grade: Literal["S", "A", "B", "C", "D", "F"] | str
    # Sports and esports win rate as a ratio from 0 to 1 (0.62 means 62%): wins over the decided sports and
    # esports markets on the wallet's record, the same figure as pnl.in_scope.win_rate and stats.win_rate on GET
    # ...
    win_rate: float
    # Deprecated since 2026-10-27 and never sent. It was Polymarket's net total P&L over every Polymarket market
    # of the wallet, and wallet figures cover sports and esports markets only (#29953). Read ...
    pnl: float
    # The wallet's realized P&L in USD on sports and esports markets, the figure the 0xinsider profile shows: the
    # record behind pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}, to cents. For a graded wallet it is
    # ...
    in_scope_realized_pnl: float
    # Sports and esports markets on the wallet's record, pnl.in_scope.markets on GET /api/v1/trader/{address}.
    # Since 2026-10-27 it no longer counts other markets (#29953). Absent when the wallet has no record.
    markets: int
    # Days since first_trade_at, to two decimals. Absent when first_trade_at is null. Until 2026-11-15 (#35479) it
    # counted from when 0xinsider first recorded the wallet, which could be years after or before its first trade.
    wallet_age_days: float
    # Additive (since 2026-11-11, #34333): sports and esports markets the wallet closed with a profit or a loss,
    # the divisor of win_rate; pnl.in_scope.markets_decided on GET /api/v1/trader/{address}. Absent when the
    # wallet ...
    markets_decided: int
    # Additive (since 2026-11-11, #34333): measured from 5 decided markets (markets_decided), not_enough_data
    # below, the floor the 0xinsider profile and leaderboards apply before they show a win rate. Below it win_rate
    # is ...
    win_rate_status: Literal["measured", "not_enough_data"] | str


class _PositionMarketRequired(TypedDict):
    # Prefixed ID (`mkt_...`).
    id: str
    condition_id: str
    title: str
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class PositionMarket(_PositionMarketRequired, total=False):
    slug: str
    event_slug: str
    # Provider-backed market_canonical category.
    category: str
    # Provider-reported outcome label (e.g. team name for sports). Separate from `side` because provider labels
    # can diverge from the binary Yes/No axis.
    outcome_label: str
    # Format: date-time.
    end_date: str


class ListPositionsResponseSnapshot(TypedDict):
    """Present only with consistency=snapshot. Dates the frozen response rows, not the provider's
    underlying observations."""
    # Format: date-time.
    as_of: str
    # Format: date-time.
    expires_at: str
    row_count: int


class _ListLargePositionsResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[LargePosition]
    has_more: bool
    meta: ResponseMeta


class ListLargePositionsResponse(_ListLargePositionsResponseRequired, total=False):
    # Opaque cursor for the next page; absent on the last page.
    next_cursor: str
    # Total ranked rows when the read model exposes a count; may be absent.
    total: int


class _LargePositionRequired(TypedDict):
    # Composite prefixed ID `pos_<wallet>:<condition_id>:<outcome_index>`.
    id: str
    # Provider discriminator. Always polymarket.
    platform: Literal["polymarket"]
    # Whether the wallet holds shares on both outcomes of this market.
    is_two_sided: bool
    # Every outcome the wallet holds, primary first. holdings[0] restates the top-level per-outcome fields; a
    # further entry is a leg those fields do not describe. No amount here is a share-proportional slice of a both-
    # sides ...
    holdings: list[LargePositionHoldingsItem]
    # Live share count for this position.
    share_count: float
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for this outcome; null when unavailable
    # (e.g. unsynced markets).
    token_id: str | None
    # Legs collapsed into this representative row for one (wallet, event, outcome side) group. 1 means standalone.
    event_leg_count: int
    # Format: date-time.
    first_seen_at: str
    # Format: date-time.
    last_updated_at: str
    trader: LargePositionTrader
    market: LargePositionMarket


class LargePosition(_LargePositionRequired, total=False):
    # Provider currentValue in USD for the outcome named by outcome_label / token_id, and for that outcome only.
    # An absent key means the provider supplied no value for this leg, not a zero position. combined_value_usd
    # carries ...
    total_size_usd: float
    # Provider unrealized mark-to-market P&L (Polymarket cashPnl) for that same one outcome. An absent key means
    # unavailable, not break-even.
    position_unrealized_pnl: float
    # The wallet's currentValue across every outcome it holds in this market. Equals total_size_usd unless
    # is_two_sided is true, and is the value the feed ranked this row by.
    combined_value_usd: float
    # The wallet's unrealized P&L across every outcome it holds in this market. Equals position_unrealized_pnl
    # unless is_two_sided is true.
    combined_unrealized_pnl: float
    # Volume-weighted entry price.
    avg_entry_price: float
    # Latest provider mark price for the position's token.
    current_price: float
    # Backend-resolved outcome label (provider outcome, else Yes/No from the binary index).
    outcome_label: str
    # Sum of the collapsed sibling legs' own holding values for this (wallet, event) group; equals total_size_usd
    # when event_leg_count = 1, and omitted when any member's value is unknown.
    event_total_value_usd: float


class _LargePositionHoldingsItemRequired(TypedDict):
    # 0 = Yes, 1 = No.
    outcome_index: int
    # Polymarket CLOB token id for this outcome; null for an unsynced market.
    token_id: str | None
    # Shares held on this outcome.
    share_count: float


class LargePositionHoldingsItem(_LargePositionHoldingsItemRequired, total=False):
    # The market's label for this outcome.
    outcome_label: str
    # Provider average entry price for this outcome.
    avg_entry_price: float
    # Provider mark price for this outcome.
    current_price: float
    # Provider currentValue for this outcome. An absent key means unavailable, not zero.
    value_usd: float
    # Provider unrealized P&L for this outcome. An absent key means unavailable, not break-even.
    unrealized_pnl: float


class _LargePositionTraderRequired(TypedDict):
    # Prefixed ID (`trd_...`).
    id: str
    address: str
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class LargePositionTrader(_LargePositionTraderRequired, total=False):
    # The wallet's name as the large-trade rows give it (trader.username on GET /api/v1/large-trades), else its
    # Polymarket pseudonym, and absent when the only name is the address itself. Profile text the wallet's owner
    # sets: ...
    username: str
    grade: Literal["S", "A", "B", "C", "D", "F"] | str
    # Sports and esports win rate as a ratio from 0 to 1 (0.62 means 62%): wins over the decided sports and
    # esports markets on the wallet's record, the same figure as pnl.in_scope.win_rate on GET
    # /api/v1/trader/{address}. ...
    win_rate: float
    # Deprecated since 2026-10-27 and never sent. It was Polymarket's net total P&L over every Polymarket market
    # of the wallet, and wallet figures cover sports and esports markets only (#29953). Read ...
    pnl: float
    # The wallet's realized P&L in USD on sports and esports markets, the figure the 0xinsider profile shows: the
    # record behind pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}, to cents. Distinct from this ...
    in_scope_realized_pnl: float
    # Sports and esports markets on the wallet's record, pnl.in_scope.markets on GET /api/v1/trader/{address}.
    # Since 2026-10-27 it no longer counts other markets (#29953). Absent when the wallet has no record.
    markets_traded: int


class _LargePositionMarketRequired(TypedDict):
    # Prefixed ID (`mkt_...`).
    id: str
    condition_id: str
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class LargePositionMarket(_LargePositionMarketRequired, total=False):
    title: str
    slug: str
    event_slug: str
    category: str


class _ListLargeTradesResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[LargeTrade]
    # Writer-backed age and coverage for this page; it is part of the representation and the ETag, while transport
    # cache facts remain in meta.
    data_quality: DataQuality
    # What the large-trade store holds (#38967). Every trade filled from applies_from is at least min_size_usd and
    # priced below max_price; a smaller or dearer Polymarket trade is out of scope, not missing.
    coverage: LargeTradeCoverage
    has_more: bool
    meta: ResponseMeta


class ListLargeTradesResponse(_ListLargeTradesResponseRequired, total=False):
    next_cursor: str
    # Total matching rows when the read model exposes a count; absent (or null) when it does not.
    total: int


class _LargeTradeRequired(TypedDict):
    # Prefixed ID (wt_...).
    id: str
    # Format: date-time.
    traded_at: str
    size_usd: float
    side: Literal["BUY", "SELL"] | str
    # Traded outcome label (e.g. "Yes"/"No"/team name), resolved provider-first from the trade's outcome_index
    # against market_canonical (index 0 -> yes, 1 -> no). Distinct axis from side (BUY/SELL): side is the trade
    # ...
    outcome: str | None
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the traded outcome; null when
    # unavailable (e.g. unsynced markets) and for a Polymarket trade recorded before 2026-04-02T00:00:00Z whose
    # traded side is ...
    token_id: str | None
    price: float
    # Current trade review score on a 0..1 scale; higher values indicate a stronger review signal. This is the
    # current response value and can differ from the recorded score. Missing measurements remain unavailable.
    review_score: float
    # Deprecated alias of review_score with the same current value and 0..1 scale. Sunset 2027-02-01 (#29352):
    # removed from V1 on that date; read review_score.
    signal_score: float
    # 0.0–1.0 review score written once when the trade row is inserted, from the trader's statistics at that
    # moment. Populated from 2026-08-03T11:59Z; older rows return null and are never backfilled, because a
    # backfill could ...
    recorded_review_score: float | None
    # 0.0–1.0 review score written once when the trade row is inserted; null before 2026-08-03T11:59Z. Deprecated
    # (#16311): `recorded_review_score` is the canonical spelling and carries the same value; this key stays on
    # the ...
    recorded_signal_score: float | None
    # Persisted live suspicion score from the scorer. Null when the row has no persisted score.
    suspicion_score: int | None
    # Persisted scorer track. Null when a legacy row has no stored track label.
    suspicion_track: Literal["whale", "fresh_conviction", "sliced_position", None] | str | None
    trader: LargeTradeTrader
    market: LargeTradeMarket
    # Closing line value against the market's stored close (GET /api/v1/market/{condition_id}/close). Always
    # present; status says whether it is measured.
    clv: LargeTradeClv


class LargeTrade(_LargeTradeRequired, total=False):
    # This fill's size relative to its market: its share count (size_usd / price) divided by the shares the market
    # has traded, Polymarket's recorded volume, which counts shares rather than dollars, as observed at or after
    # the ...
    market_volume_share: float


class _LargeTradeTraderRequired(TypedDict):
    id: str
    address: str
    # The grade the trader held when the trade happened, from recorded grade history (recorded from
    # 2026-09-19T23:00Z). Null unless grade_at_trade_status is graded. Never today's grade projected backward.
    grade_at_trade: Literal["S", "A", "B", "C", "D", "F", None] | str | None
    # graded: grade_at_trade holds the recorded grade. ungraded: the trader was recorded without a grade at that
    # moment. unknown: no record covers the moment, which is every trade before 2026-09-19T23:00Z and a trade that
    # ...
    grade_at_trade_status: Literal["graded", "ungraded", "unknown"] | str
    # The wallet's first trade 0xinsider recorded. Null until the wallet has one. Format: date-time.
    first_trade_at: str | None
    # True when first_trade_at is under 30 days old, the wallets the site's New wallets view shows. Null when
    # first_trade_at is null.
    is_new_wallet: bool | None
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class LargeTradeTrader(_LargeTradeTraderRequired, total=False):
    username: str
    # The trader's grade today, on every row however old. For what the grade was when the trade happened, read
    # grade_at_trade.
    grade: Literal["S", "A", "B", "C", "D", "F"] | str


class _LargeTradeMarketRequired(TypedDict):
    id: str
    condition_id: str
    title: str
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class LargeTradeMarket(_LargeTradeMarketRequired, total=False):
    slug: str
    # Provider-backed market_canonical category.
    category: str


class LargeTradeClv(TypedDict):
    """Closing line value against the market's stored close (GET /api/v1/market/{condition_id}/close).
    Always present; status says whether it is measured."""
    # The CLV definition, clv@v1.
    basis_version: str
    # The anchor pre_kickoff was judged against: the stored close's anchor, else the market's kickoff. Format:
    # date-time.
    close_anchor_at: str | None
    # The traded outcome's closing price, 0 to 1, whenever a usable close is stored and the outcome is known, in
    # play included.
    close_price: float | None
    # Cents per share, positive when the trade beat the close: buy is (close_price - price) * 100, sell is (price
    # - close_price) * 100. Gross of fees. Computed from the trade's exact stored price; price on the wire is
    # rounded ...
    clv_cents: float | None
    # Whether the trade filled before close_anchor_at. null when the market has no anchor.
    pre_kickoff: bool | None
    # measured: clv_cents is set. in_play: traded at or after the close anchor (kickoff), no CLV is defined.
    # pending: traded before kickoff and the market's close is not stored yet. unavailable: see
    # unavailable_reason.
    status: Literal["measured", "in_play", "pending", "unavailable"] | str
    # Set exactly when status is unavailable. The market's reasons (see MarketClose.unavailable_reason), plus
    # anchor_stale (the kickoff moved after the close was captured) and outcome_unknown (the traded outcome is not
    # known ...
    unavailable_reason: Literal["no_observation_in_lookback", "provider_empty_window", "provider_invalid_contract", "capture_window_closed", "no_game_start_time", "not_one_sided_resolution", "not_captured", "close_token_mismatch", "anchor_stale", "outcome_unknown"] | str | None
    # clv_cents - taker_fee_cents: the CLV after the fee the fill paid, cents per share. Set exactly when both are
    # set.
    clv_after_fees_cents: float | None
    # The fee the fill paid as taker, cents per share, from the exchange's on-chain record of the fill (the
    # OrderFilled event in its Polygon receipt); the trader is its taker. Polymarket charges only takers, so a
    # buy's fee ...
    taker_fee_cents: float | None


class LargeTradeCoverage(TypedDict):
    """The capture rule the large-trade store applies (#38967), read from the same constants the ingest
    filters on."""
    # The smallest trade stored, in USD: 10000. A trade under it, filled from applies_from, is not stored, so no
    # min_size returns it.
    min_size_usd: int
    # A trade priced at or above this (0.97), filled from applies_from, is not stored.
    max_price: float
    # When this rule took effect: 2026-07-06T00:00:00Z. Older rows were kept from about 3,000 USD at any price;
    # see the history route for the rules by period. Format: date-time.
    applies_from: str


class _ListWhaleTradesResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[LargeTrade]
    # Writer-backed age and coverage for this page; it is part of the representation and the ETag, while transport
    # cache facts remain in meta.
    data_quality: DataQuality
    # What the large-trade store holds (#38967). Every trade filled from applies_from is at least min_size_usd and
    # priced below max_price; a smaller or dearer Polymarket trade is out of scope, not missing.
    coverage: LargeTradeCoverage
    has_more: bool
    meta: ResponseMeta


class ListWhaleTradesResponse(_ListWhaleTradesResponseRequired, total=False):
    next_cursor: str
    # Total matching rows when the read model exposes a count; the key is absent when it does not.
    total: int


class _ListLargeTradeHistoryResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[LargeTrade]
    # Writer-backed age and coverage for this page; it is part of the representation and the ETag, while transport
    # cache facts remain in meta.
    data_quality: DataQuality
    # What the large-trade store holds (#38967). Every trade filled from applies_from is at least min_size_usd and
    # priced below max_price; a smaller or dearer Polymarket trade is out of scope, not missing.
    coverage: LargeTradeCoverage
    has_more: bool
    meta: LargeTradeHistoryMeta


class ListLargeTradeHistoryResponse(_ListLargeTradeHistoryResponseRequired, total=False):
    next_cursor: str
    # Total matching rows when the read model exposes a count; the key is absent when it does not.
    total: int


class _LargeTradeHistoryMetaRequired(TypedDict):
    # Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    # accounting row and its log lines.
    request_id: str
    cached: bool
    source: LargeTradeHistoryMetaSource
    completeness: LargeTradeHistoryMetaCompleteness


class LargeTradeHistoryMeta(_LargeTradeHistoryMetaRequired, total=False):
    # Cache age in seconds; the key is absent when the response was not cached.
    cache_age_s: int


class LargeTradeHistoryMetaSource(TypedDict):
    kind: Literal["local_replay"]
    table: Literal["whale_alerts"]
    provider_fetch_at_request_time: Literal[False]


class LargeTradeHistoryMetaCompleteness(TypedDict):
    status: Literal["best_effort"]
    # Explains that local replay completeness can vary by market and time window.
    reason: str


class _ListWhaleTradeHistoryResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[LargeTrade]
    # Writer-backed age and coverage for this page; it is part of the representation and the ETag, while transport
    # cache facts remain in meta.
    data_quality: DataQuality
    # What the large-trade store holds (#38967). Every trade filled from applies_from is at least min_size_usd and
    # priced below max_price; a smaller or dearer Polymarket trade is out of scope, not missing.
    coverage: LargeTradeCoverage
    has_more: bool
    meta: LargeTradeHistoryMeta


class ListWhaleTradeHistoryResponse(_ListWhaleTradeHistoryResponseRequired, total=False):
    next_cursor: str
    # Total matching rows when the read model exposes a count; absent (or null) when it does not.
    total: int


class GetLargeTradeResponse(TypedDict):
    object: Literal["large_trade"]
    data: LargeTradeDetail
    meta: ResponseMeta


class LargeTradeDetail(LargeTrade):
    counterparty_analysis: CounterpartyAnalysis


class _CounterpartyAnalysisRequired(TypedDict):
    status: Literal["available", "partial", "unavailable"] | str
    execution_count: int
    available_execution_count: int
    unavailable_execution_count: int
    executions: list[CounterpartyExecution]


class CounterpartyAnalysis(_CounterpartyAnalysisRequired, total=False):
    unavailable_reason: str
    # Deterministic immutable membership snapshot for this detail response.
    snapshot_id: str
    # Stable digest binding page cursors to one snapshot and execution set.
    analysis_id: str
    # Stable cursor after the last execution included in the bounded inline page.
    executions_next_cursor: str


class _CounterpartyExecutionRequired(TypedDict):
    execution_id: str
    # Polymarket exchange contract that emitted the execution: `ctf_v2` the CTF Exchange v2, `neg_risk_ctf_v2` the
    # Neg Risk CTF Exchange v2, `exchange_v3` ExchangeV3, which settles Polymarket Protocol V2 binary and neg-risk
    # ...
    exchange_family: Literal["ctf_v2", "neg_risk_ctf_v2", "exchange_v3"] | str
    transaction_hash: str
    orders_matched_log_index: int
    taker: CounterpartyParticipant
    makers: list[CounterpartyParticipant]


class CounterpartyExecution(_CounterpartyExecutionRequired, total=False):
    # Stable cursor after the last maker included in the bounded inline page.
    makers_next_cursor: str


class _CounterpartyParticipantRequired(TypedDict):
    counterparty_key: str
    # Lowercase Polygon wallet from the exact OrderFilled log.
    execution_wallet: str
    identity_status: Literal["resolved", "infrastructure", "unavailable"] | str
    maker_fill_count: int
    # Exact decimal shares.
    filled_shares: str
    # Exact decimal USDC amount.
    filled_usdc: str
    # Participant share of the exact execution, from 0 through 100.
    share_pct: str
    match_breakdown: list[CounterpartyMatchBreakdown]


class CounterpartyParticipant(_CounterpartyParticipantRequired, total=False):
    resolved_user_id: str
    wallet_family: str
    resolution_block: int
    resolution_source: str
    display_name: str
    grade: str
    # Latest nonfuture recorded wallet-wide trade time for the tracked trader supplying this participant's grade.
    # Omitted when unavailable; not the receipt time or the owner EOA's activity. Trader context is read with the
    # ...
    last_traded_at: str
    # 0xinsider profile path segment for this participant, present only when the execution wallet has a tracked
    # trader: `@<username>` when that username resolves to the trader alone, otherwise the trader's lowercase
    # wallet. ...
    profile_segment: str


class CounterpartyMatchBreakdown(TypedDict):
    match_type: Literal["COMPLEMENTARY", "MINT", "MERGE"] | str
    maker_fill_count: int
    # Exact decimal shares.
    filled_shares: str


class GetWhaleTradeResponse(TypedDict):
    object: Literal["whale_trade"]
    data: LargeTradeDetail
    meta: ResponseMeta


class ListLargeTradeCounterpartyExecutionsResponse(TypedDict):
    object: Literal["counterparty_analysis"]
    data: CounterpartyAnalysis
    meta: ResponseMeta


class ListLargeTradeCounterpartyMakersResponse(TypedDict):
    object: Literal["counterparty_maker_page"]
    data: CounterpartyMakerPage
    meta: ResponseMeta


class _CounterpartyMakerPageRequired(TypedDict):
    analysis_id: str
    snapshot_id: str
    execution_id: str
    items: list[CounterpartyParticipant]


class CounterpartyMakerPage(_CounterpartyMakerPageRequired, total=False):
    # Cursor bound to the analysis, execution, last full-denominator share total, and wallet.
    next_cursor: str


class _ListLeaderboardResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[LeaderboardEntry]
    has_more: bool
    meta: LeaderboardResponseMeta


class ListLeaderboardResponse(_ListLeaderboardResponseRequired, total=False):
    next_cursor: str
    # Total matching rows when the read model exposes a count; the key is absent when it does not.
    total: int
    summary: LeaderboardSummary


class _LeaderboardEntryRequired(TypedDict):
    id: str
    address: str
    # Provider platform. Always polymarket.
    platform: Literal["polymarket"]
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class LeaderboardEntry(_LeaderboardEntryRequired, total=False):
    username: str
    grade: Literal["S", "A", "B", "C", "D", "F"] | str
    # Hot-streak tier (trailing-7d cross-sectional percentile); a separate axis from the all-time grade. Omitted
    # when there is no recent activity.
    streak_tier: Literal["hot", "rising", "neutral", "cooling", "cold"] | str
    score: float
    # Deprecated since 2026-10-27 and never sent. It was Polymarket's all-time leaderboard P&L, which covered
    # every Polymarket market of the wallet, and wallet figures cover sports and esports markets only (#29971).
    # Read ...
    pnl: float
    # Deprecated since 2026-10-27 and never sent. It was native Polymarket realized P&L over every Polymarket
    # market of the wallet, and wallet figures cover sports and esports markets only (#29971). Read
    # in_scope.realized_pnl.
    realized_pnl: float
    # Deprecated since 2026-10-27 and never sent. It was the neg-risk conversion correction to the wallet-wide
    # realized_pnl (#29971). Its sports and esports part is inside in_scope.realized_pnl.
    pnl_correction: PnlCorrection
    # Deprecated since 2026-10-27 and never sent. It was full-history USD cash volume over every Polymarket market
    # of the wallet, and wallet figures cover sports and esports markets only (#29971).
    volume: float
    # Sports and esports markets on the wallet's record, the same count as in_scope.markets. Since 2026-10-27
    # (#29971); before, it counted every Polymarket market. Sent exactly when in_scope is.
    markets_traded: int
    # The wallet's sports and esports win rate, in_scope.win_rate rounded to four places. Since 2026-10-27
    # (#29971); before, it covered every Polymarket market. ?category= decides WHICH wallets are listed (the
    # wallet must be ...
    win_rate: float
    # Additive (#27859): the wallet's sports and esports record, the same object as GET /api/v1/trader/{address}
    # pnl.in_scope, as of the leaderboard's last refresh. The 0xinsider leaderboard page shows and sorts by ...
    in_scope: TraderPnlInScope
    # Additive (#32270): the wallet's edge over the price paid on its sports and esports markets, the figures the
    # 0xinsider leaderboard page's Edge column states for the row. sort=edge orders by price_edge.edge. Omitted
    # when ...
    price_edge: LeaderboardPriceEdge
    # Observed trading style identifier. New rows use two_sided, category_focused, high_activity, diversified,
    # mixed, or unclassified, counted over the wallet's sports and esports markets only. Historical identifiers
    # remain ...
    strategy_type: str
    # When the wallet last traded: its most recent recorded trade, as of the leaderboard row's last refresh, which
    # re-reads it hourly, so a new trade can take about an hour to show. It agrees with the activity filter: every
    # ...
    last_active: str
    # Additive (since 2026-11-11, #34333): in_scope.win_rate_status, lifted to the row beside win_rate. measured
    # from 5 decided markets (in_scope.markets_decided), not_enough_data below, the floor the 0xinsider
    # leaderboard ...
    win_rate_status: Literal["measured", "not_enough_data"] | str
    # Additive (since 2026-11-25, #36706): the wallet's sports and esports volume over the request's window, the
    # value a sort=volume&window= page is ordered by. Sent on every entry of a page with window, and only there.
    # Until ...
    window_volume: LeaderboardWindowVolume
    # Additive (since 2026-12-01, #37269): deterministic execution-mode classification over the wallet's settled
    # sports and esports $20+ sample markets (pregame_directional, in_play, two_sided, endgame_harvester, or
    # mixed). ...
    execution_mode: LeaderboardExecutionMode


class _LeaderboardPriceEdgeRequired(TypedDict):
    # Settled sports and esports markets of $20 or more at a known entry price that the edge is measured over.
    markets: int
    # Share of those markets whose bought side won, 0-1.
    hit_rate: float
    # Mean entry price paid, 0-1.
    avg_price: float
    # hit_rate minus avg_price, full precision. The value sort=edge orders by.
    edge: float
    # Whether the edge ranks. ranked: at least 30 such markets, and the share of the decided ones that made money
    # at settlement within 10 points of the win rate over the same markets. too_few_markets: fewer than 30. ...
    status: Literal["ranked", "too_few_markets", "sample_mismatch"] | str


class LeaderboardPriceEdge(_LeaderboardPriceEdgeRequired, total=False):
    """Edge over the price paid (#32270): how often the side a wallet bought won, minus the average price
    it paid, over its settled sports and esports markets of $20 or more at a known entry price.
    Probabilities throughout: edge 0.12 is 12 percentage points. A wallet buying at 99 cents that wins
    every market has an edge of about 0.01. A market bought on both sides counts by its shares: the
    winning side's share of the shares bought is its hit, the cost over those shares its price."""
    # Why the leaderboard does not rank a ranked edge. record_incomplete: the wallet's stored sports and esports
    # record shows more profit than Polymarket reports for it, so some losing markets are likely missing. Omitted
    # when ...
    hold: Literal["record_incomplete"]


_LeaderboardWindowVolumeFields = TypedDict("_LeaderboardWindowVolumeFields", {
    # USD volume over the UTC days from to to, to the cent. 0 for a wallet with no sports or esports fill in them.
    "volume": "float",
    # The window's first UTC day. Format: date.
    "from": "str",
    # The window's last UTC day, today: counted up to the row's latest refresh, so a partial day. Format: date.
    "to": "str",
}, total=True)

class LeaderboardWindowVolume(_LeaderboardWindowVolumeFields):
    """Sports and esports volume over a window of UTC days (#36706), on the basis of the lifetime volume
    sort=volume orders by and GET /api/v1/trader/{address} serves as stats.total_volume: shares times
    price of the wallet's fills, fees excluded."""


class _LeaderboardResponseMetaRequired(TypedDict):
    # Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    # accounting row and its log lines.
    request_id: str
    cached: bool
    # Advisory request weight (relative compute cost). 1 for simple reads; higher for heavier endpoints. Not a
    # credit/price.
    cost: int


class LeaderboardResponseMeta(_LeaderboardResponseMetaRequired, total=False):
    """meta on GET /api/v1/leaderboard: the ResponseMeta fields, then the ranking snapshot the page was
    read from."""
    # Cache age in seconds. Omitted when the response was not cached, and also when it was cached but its age
    # cannot be established (an entry stored before its cache carried a computed instant). Never a placeholder: an
    # ...
    cache_age_s: int
    # Committed PostgreSQL-owned leaderboard generation for the returned rows and cursor. Present on GET
    # /api/v1/leaderboard; omitted on endpoints that do not read this ranking.
    ranking_generation: int
    # Authoritative RFC3339 timestamp from cache_generations.updated_at for ranking_generation. It is read in the
    # same repeatable-read snapshot as the leaderboard rows and is not request time, cache write time, or row ...
    ranking_as_of: str
    # GET /api/v1/leaderboard only. The cursor's ranking_generation, set when this page continued a cursor from an
    # earlier ranking that moved under it: the rows follow the cursor's boundary in the ranking named by ...
    continued_from_generation: int


class LeaderboardSummary(TypedDict):
    """The whole board's totals, the counts the 0xinsider leaderboard page shows (#32737), read with the
    ranking snapshot the page is served at. Sent on every page of a request with no category, strategy
    or execution_mode, whatever its sort, dir and activity, which order or split the same wallets.
    Omitted on a category, strategy or execution_mode page, which lists a subset these totals do not
    describe, and while the ranking has no totals for the served generation."""
    # Ranked wallets on the board: the wallets the unfiltered list pages through.
    ranked_total: int
    # Ranked wallets by grade. Every ranked wallet is graded S, A or B, so the three sum to ranked_total.
    by_grade: LeaderboardSummaryByGrade
    # Ranked wallets whose last trade was 30 days or less before as_of: the wallets activity=active lists.
    # ranked_total minus active_30d is the activity=inactive count.
    active_30d: int
    # When the totals were counted, UTC. They are recounted about once a minute while the ranking is current.
    # Format: date-time.
    as_of: str


class LeaderboardSummaryByGrade(TypedDict):
    """Ranked wallets by grade. Every ranked wallet is graded S, A or B, so the three sum to ranked_total."""
    S: int
    A: int
    B: int


class GetPickOfTheDayResponse(TypedDict):
    object: Literal["pick_of_the_day"]
    data: PickOfTheDay | PickOfTheDayNoEntitledPicks | GetPickOfTheDayResponseData3
    meta: ResponseMeta


class _PickOfTheDayRequired(TypedDict):
    # Full success containing entitled proof-readable picks.
    state: Literal["full"]
    # Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    # existing V1 clients keep parsing. Identify a pick by pick_id.
    supersedes_pick_id: str | None


class PickOfTheDay(_PickOfTheDayRequired, total=False):
    # The pick's local publication date (YYYY-MM-DD). Format: date.
    pick_date: str
    # Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling.
    pick_rank: int
    # Published picks for this product day in the returned display order. Use pick_id for identity.
    picks: list[PickOfTheDay]
    # Number of items in `picks`: the proof-readable picks. Picks held in `proof_pending_picks` are not counted.
    pick_count: int
    # Rank-ordered entitled selections that have not released. Every row retains release_at and kickoff;
    # unauthorized scheduled ranks appear only in identity-free locked_picks.
    scheduled_picks: list[ScheduledPickSlot]
    # Human-readable matchup (e.g. "Portugal vs. Uzbekistan").
    matchup: str
    # Recorded canonical sport category. Prefer display_category for the public competition label.
    category: str
    # Frozen public presentation category. Tennis uses the provider-verified ATP or WTA tour, including Wimbledon
    # and doubles; unknown tours retain Tennis. Every men's and women's cricket competition uses Cricket. Other
    # ...
    display_category: str
    # Provider platform. Always polymarket.
    platform: Literal["polymarket"]
    # The pick's stored release instant. Use the returned timestamp; published_at records when publication
    # occurred. Format: date-time.
    release_at: str
    # True only before the pick's stored release instant (a pre-release embargo flag); effectively always false on
    # a served, already-published pick. To detect that the backed game has kicked off, use `game_started`.
    is_locked: bool
    # Clock flag: true once the pick's stored start has passed (kickoff <= now), so the snapshotted pre-game price
    # is no longer actionable. This is a clock comparison, not a provider read of play: a postponed, delayed, or
    # ...
    game_started: bool
    # Whether the backed game is over, from the game's scoreboard. Once the game is recorded as finished it stays
    # true, on later reads and on past days. A pick settled `win` or `loss` reads true unless the live scoreboard
    # ...
    game_ended: bool
    # Settlement outcome of the backed side; 'pending' until the market resolves.
    outcome: Literal["pending", "win", "loss", "void"] | str
    # Pre-formatted SETTLEMENT STATUS for display: "Win" / "Loss" / "Void" / "Pending" -- the outcome enum above
    # as a label. Convenience only; outcome is the source value. NOTE: this is the win/loss STATUS, not the backed
    # ...
    outcome_display: str
    # The backed side as a short label: a team for a moneyline (e.g. "Bengals"), the team and handicap for a
    # spread (e.g. "Seahawks (-14.5)"), the line and side for a total (e.g. "O/U 38.5 (Under)"), or "{team} to
    # advance" ...
    pick_outcome_label: str
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the backed outcome; omitted when
    # unavailable (e.g. unsynced markets).
    token_id: str
    # The backed side as the pick's headline reads it (e.g. "Bengals to win", "Seahawks (-14.5)", "O/U 38.5
    # (Under)").
    position: str
    # One-line summary of which side sharp money is backing. On a pick dated 2026-08-12 or later it counts the S
    # and A grade wallets the pick lists on the backed side, the sharp_wallet_count value, and names those grades:
    # "26 ...
    side_summary: str
    # S/A wallet count of the wallets the pick lists on the backed side, in the public V1 compatibility
    # projection.
    sharp_wallet_count: int
    # Deprecated spelling of sharp_wallet_count with the same value.
    smart_wallet_count: int
    # Best recorded S/A grade in the public V1 compatibility projection. Absent when the pick lists no S or A
    # grade wallet, for example a pick that lists only B grade wallets; display_holders lists every grade.
    top_grade: str
    # Recorded graded-flow magnitude in USD on the backed side. Absent when the recorded value is zero, and on
    # every pick that carries lead_backer.
    sharp_usd: float
    # Deprecated spelling of sharp_usd with the same value.
    smart_usd: float
    # Frozen pre-game probability (0..1) for the backed side, written once at publication. It is the Polymarket
    # CLOB order book midpoint at release, not an executed fill: a buyer lifts the ask, so a subscriber's own
    # entry is ...
    backed_price: float
    # Full-only disclosure when backed_price was recovered from provider history within 30 seconds before
    # publication. Render beside the price. Absent for ordinary publication captures and teasers; this is a
    # historical ...
    entry_price_note: str
    # Pre-formatted backed_price as cents-on-the-dollar odds, to ONE decimal: "62.0c" / "99.9c". Never rounded to
    # a whole cent -- a 99.9c favorite is not a 100c certainty. Convenience only; backed_price is the source
    # value. ...
    odds_display: str
    # The stake this pick was valued at, in USD: stake_units * 1000 since 2026-09-22 (1000 for 1u Sharp and
    # earlier flat-stake picks, 1500 for 1.5u Epic, 3500 for 3.5u Legendary, 10000 for 10u Mythic; flat 100 before
    # ...
    stake_usd: float
    # Gross return of stake_usd at the frozen midpoint price (stake_usd / backed_price). A real fill pays the ask,
    # so an executed stake usually returns a little less. Omitted with backed_price.
    return_usd: float
    # The same return on a literal $100 (100 / backed_price), kept for compatibility: the field predates stake_usd
    # and its name promises the $100 basis, so a client that scales it to its own stake stays right. Present
    # exactly ...
    return_per_100: float
    # Pre-formatted return_usd as USD with cents and thousands separators: "$1,612.90" / "$12,500.00". The GROSS
    # return (the stake included), so it carries no sign. Convenience only; return_usd is the source value.
    # Omitted ...
    payout_display: str
    # Pre-formatted PROFIT on the stake -- return_usd minus stake_usd, i.e. the payout net of what you put in --
    # as a signed USD string: "+$612.90". Distinct from payout_display, which is gross. Omitted when return_usd
    # is.
    profit_display: str
    # Backend-owned CLV capture disposition. "pending" means no capture decision exists yet; terminal provider or
    # quality statuses remain distinguishable. The raw close price and timestamp are never serialized.
    clv_status: str
    # Backend-owned CLV evidence basis. `frozen_displayed_entry` uses the persisted displayed entry.
    # `historical_provider_entry` uses a known-CLOB point at or before publication.
    # `historical_provider_price_match` requires the ...
    clv_basis: str
    # Closing-line value toward the backed side, computed as (close / entry - 1) * 100. The basis-specific
    # provider p entry must match the stored display; historical_provider_price_match also requires source
    # provenance to ...
    clv_pct: float
    # Backend-formatted signed CLV percentage, present exactly when clv_pct is present.
    clv_display: str
    # Backend-owned CLV formula text with the entry probability, close probability, and rounded result. Provider
    # timestamps remain private.
    clv_explanation: str
    # Net return for the pick in base units: (return_usd - stake_usd) / 1000, where 1u is $1,000 and each pick
    # stakes stake_units (1u Sharp and earlier flat-stake picks, 1.5u Epic, 3.5u Legendary, 10u Mythic). Omitted
    # when ...
    unit_score: float
    # Backend-formatted signed unit score, present exactly when unit_score is present.
    unit_score_display: str
    # Recorded sharp-money share as a 0..1 fraction. This is not a winning probability. Absent on every pick dated
    # 2026-08-12 or later, whose recorded share is on the pick's own grade basis (B grade wallets included until
    # ...
    sharp_pct: float
    # Recorded market-implied probability as a 0..1 fraction when available.
    market_pct: float
    # Optional recorded specialist facts on a full response. These describe the trader, not the pick's win
    # probability. Omitted when no recorded specialist is available.
    qualifying_expert: PickOfTheDayQualifyingExpert
    # Public V1 S/A wallet count on the backed side, equal to sharp_wallet_count.
    traders: int
    # Recorded aggregate backed-side position value in USD, not a live balance or entry cost. Absent on every pick
    # dated 2026-08-12 or later, whose recorded value is on the pick's own grade basis (B grade wallets included
    # ...
    backed_sharp_usd: float
    # Bounded S/A holder display projection from the recorded snapshot. Historical rows retain their recorded
    # display shape.
    holders: list[PickHolder]
    # Optional recorded holder roster in display order, with lead_backer first when present. Preserve the returned
    # order. The roster can include wallets outside the recorded count and aggregate fields; do not derive ...
    display_holders: list[PickHolder]
    # S/A holder count for the public V1 compatibility projection. display_holders can include additional grades.
    # sharp_positioned_usd and backed_side_share count every grade the pick lists, so a pick that lists only B
    # grade ...
    holder_count: int
    # Display-ready explanation of the recorded pick. Render the returned text rather than reconstructing it from
    # holder counts or grades.
    thesis: str
    # Canonical web market URL.
    market_url: str
    # The pick's event on Polymarket, carrying the 0xinsider tags:
    # `https://polymarket.com/event/<event_slug>?via=0xinsider&r=0xinsidercom`. Present whenever `event_slug` is.
    polymarket_url: str
    # The canonical /event game-page slug (one neutral page per game); omitted when the game has no neutral event
    # page.
    event_slug: str
    # Backend-resolved /event destination slug for the source market. Omitted outside full responses; null is an
    # authoritative no-link decision.
    event_link_slug: str | None
    # Provider-first sports context for the pick's market (team logos, league branding, live score). Full-state
    # only; omitted when the pick is not a team-sports market.
    sports_context: PickSportsContext
    # Risk disclaimer shown with every pick.
    disclaimer: str
    # Entitled published picks whose holder proof is unreadable, ordered by rank. Unauthorized ranks appear only
    # in locked_picks and cannot trigger proof warming. Read retry_at for the next read.
    proof_pending_picks: list[ProofPendingPickSlot]
    # Optional full-response entry authorization. The pick's release issues it once, only when a fresh check then
    # finds the pick meets the selection standard in force at release and its current price still allows an entry.
    # A ...
    entry_authorization: PotdEntryAuthorization
    # Unauthorized unresolved published or scheduled ranks. Contains no game, provider identity, price, or
    # identifying clock. Pro may upgrade to Max to open these ranks.
    locked_picks: list[PickOfTheDayLockedPick]
    # Actionable status, including Upgrade to Max when only locked ranks are published.
    message: str
    # Stable pick row identity as decimal text. Never use a quality rank as identity.
    pick_id: str
    # Compatibility release slot. No quality claim; historic scheduling order is retained.
    publication_order: int
    # Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    # original free slot.
    is_free_selection: bool
    # Optional full-only lead wallet publication facts: the profitable wallet whose position and record certified
    # the pick when it was released. Many picks have no certified lead, and a pick released without one never
    # gains ...
    lead_backer: PickLeadBacker
    # On the top level of today's set read. The instant until which today's list of published picks can still
    # grow: present while another pick can still be added to the day, absent once the day is final. Absent for a
    # past ...
    more_picks_until: str
    # Display identity for the pick's game: the league and the two sides, with names, crests and records, and for
    # a tennis player the headshot, tour and ranking. Sent on a pick whose sports identity resolved; absent ...
    public_sports_identity: PickOfTheDayPublicSportsIdentity
    # When the pick was published: the recorded instant, the same one the archive returns for it. release_at is
    # the scheduled release. Sent on every pick; absent with the other pick fields on a state=none body. Format:
    # ...
    published_at: str
    # When outcome was LAST written to a settled value (RFC3339 UTC), the same instant the archive and the
    # commitment ledger return for the pick. It moves with a corrected market re-mapping an already-settled pick.
    # Omitted ...
    resolved_at: str
    # When the backed game starts (RFC3339 UTC): the same instant the 0xinsider site shows for the pick, read from
    # the provider's current schedule, so a rescheduled game shows its new start, else the start recorded with the
    # ...
    kickoff: str
    # The Sharp side share the pick's page shows, from the same recorded value: of all the dollars graded wallets
    # held in the market, on both sides, the part on the backed side, as a fraction from 0 to 1 (pick 2153 reads
    # ...
    backed_side_share: float
    # The Sharp positioned value the pick's page shows, from the same recorded value: the dollars, in USD, that
    # the wallets the pick counts held on the backed side, on the same grade basis as backed_side_share. When the
    # ...
    sharp_positioned_usd: float
    # Every graded wallet holding the backed side when the pick was selected, listed or not, on the grade basis of
    # backed_side_share (S or A; S, A or B on picks selected from 2026-08-12 until late November 2026): the
    # wallets ...
    side_graded_wallet_count: int
    # Those wallets' gross USD on the backed side when the pick was selected, sent only beside
    # side_graded_wallet_count and only when above zero. It values every share at selection, so it can differ from
    # sharp_positioned_usd. ...
    side_graded_usd: float
    # The pick's sealed pre-game commitment as 64 lowercase hex characters: the commitment_hash its entry in GET
    # /api/v1/pick-of-the-day/ledger/{pick_id} and the public repository github.com/0xinsider/picks carry. Sent
    # with ...
    commitment_hash: str
    # The game start the sealed commitment bound (RFC3339 UTC): the start the pick was released against, the
    # kickoff its opened ledger payload carries. kickoff follows the provider's current schedule, so the two
    # differ when ...
    committed_kickoff: str
    # The same instant as kickoff, under the name the 0xinsider site's own pick body uses. Sent whenever kickoff
    # is. Additive and optional. Format: date-time.
    game_start_time: str
    # When the pick's release read of its listed wallets was taken (RFC3339 UTC): the first accepted read of the
    # backed side's holders, stored once at release and never read again, keeping only the wallets display_holders
    # ...
    holders_observed_at: str
    # The page of the public ledger file in github.com/0xinsider/picks that records this pick's product day; its
    # history shows the commit that recorded the hash. Sent with commitment_hash. Additive and optional.
    ledger_url: str
    # When the daily wallet-record pass behind the listed wallets' records began (RFC3339 UTC), from the same
    # stored release read as holders_observed_at and under the same conditions: the oldest a listed wallet's
    # records can ...
    records_as_of: str
    # When the commitment was sealed (RFC3339 UTC), the sealed_at its ledger entry carries; always before
    # committed_kickoff. Sent with commitment_hash. Additive and optional. Format: date-time.
    sealed_at: str
    # The backed market's Polymarket sports market type as recorded with the pick: moneyline, spreads, totals,
    # map_handicap and others, the value the archive row returns for the pick. Omitted when the market states
    # none. ...
    sports_market_type: str
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # every ...
    protocol_version: Literal["v1", "v2"] | str
    current_odds_display: str
    current_price: float
    share_grades: Literal["s_a", "s_a_b"] | str
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    season: int
    season_label: str
    season_number: int
    season_year: int
    stake_units: float
    stake_units_display: str
    win_profit_units: float
    win_profit_units_display: str
    win_profit_usd: float
    win_profit_usd_display: str
    backing_status: Literal["active", "exited_pregame"] | str
    # Provider-observed live flag from the game's scoreboard (same source as /api/v1/games): true while the
    # provider reports the game in play, false when it reports the game not in play. Omitted when no scoreboard
    # carries a ...
    game_live: bool
    # Normalized provider match status from the game's scoreboard (same vocabulary as /api/v1/games
    # status.match_status). Omitted when no scoreboard carries a status; absence is unknown.
    game_status: Literal["scheduled", "in_progress", "halftime", "penalty_shootout", "delayed", "suspended", "final", "final_overtime", "final_shootout", "awarded", "forfeit", "not_necessary", "postponed", "cancelled", "unknown"] | str
    # True when a settled soccer pick's displayed final score includes extra time or penalties while the market
    # resolves on 90 minutes plus stoppage time. Absent on all other picks.
    score_includes_extra_time: bool
    # Short disclosure paired with score_includes_extra_time explaining that the displayed final score includes
    # extra time while the market settled on 90-minute regulation plus stoppage time. Absent on all other picks.
    score_settlement_note: str


class ScheduledPickSlot(TypedDict):
    """An entitled same-day slot with a future scheduled release: stable identity and backend-owned
    release/kickoff instants. It leaves this list at its release instant; an unpublished slot is never a
    delayed recommendation. No matchup, category, platform, side, price, or holder fields appear before
    release. Unauthorized scheduled ranks appear only in locked_picks."""
    # Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling.
    pick_rank: int
    # The slot's future release instant. Remove this preview at that instant and read again for published picks; a
    # scheduled slot does not guarantee publication. Format: date-time.
    release_at: str
    # The backed game's current kickoff instant. Format: date-time.
    kickoff: str
    # Stable pick row identity as decimal text. Never use a quality rank as identity.
    pick_id: str
    # Compatibility release slot. No quality claim; historic scheduling order is retained.
    publication_order: int
    # Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    # original free slot.
    is_free_selection: bool
    # Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    # existing V1 clients keep parsing. Identify a pick by pick_id.
    supersedes_pick_id: str | None


class _PickOfTheDayQualifyingExpertRequired(TypedDict):
    # Trader wallet address.
    address: str
    # Provider display name, or null for an unnamed wallet.
    name: str | None
    # Recorded trader grade. Public V1 preserves its S/A compatibility projection.
    grade: str | None
    # The canonical sport bucket the win rate was measured over (for example Basketball). Can be BROADER than the
    # pick's display_category, which names an exact league such as NBA; label the rate with this field, never with
    # ...
    canonical_category: str
    # Share of the trader’s settled markets in canonical_category (closed by selling out, or resolved) with
    # positive realized P&L, as a 0..1 fraction. Null when not measured. This is a trader statistic, not the
    # pick’s ...
    win_rate: float | None
    # Number of settled markets behind win_rate; null when not measured.
    n_resolved: int | None
    # Recorded Polymarket position value on the backed outcome, in USD. It can change after this snapshot.
    position_usd: float
    # Timestamp of the recorded trader statistics. Format: date-time.
    stats_computed_at: str


class PickOfTheDayQualifyingExpert(_PickOfTheDayQualifyingExpertRequired, total=False):
    """Optional recorded specialist facts on a full response. These describe the trader, not the pick's win
    probability. Omitted when no recorded specialist is available."""
    # Recorded position value on the other outcome of this market, in USD. Omitted when not recorded; zero is a
    # measured value.
    opposite_position_usd: float


class _PickHolderRequired(TypedDict):
    address: str
    name: str | None
    # All-time trader grade (S, A, B, C, D, F).
    grade: str | None
    # The UTC day of the wallet's most recent recorded trade, served as that day's 00:00:00Z, stamped at serve
    # time from its current trader record rather than frozen with the pick. It changes at most once a day per
    # wallet, so ...
    last_traded_at: str | None
    shares: float


class PickHolder(_PickHolderRequired, total=False):
    # 0xinsider profile path segment this wallet links to: `@<username>` when that username resolves to this
    # wallet alone, otherwise the lowercase wallet. Percent-encode the part after `@` and append to ...
    profile_segment: str
    # USD entry value of this wallet's position: `shares` times the pick's frozen `backed_price`. An entry
    # valuation, never a live balance or the provider's current value. Omitted when the holder snapshot has no
    # valid price.
    entry_value_usd: float
    # This wallet's win rate in the pick's canonical category bucket (the pick's `category` field, e.g. Basketball
    # -- label the rate with it, never with the narrower `display_category` league, except when ...
    category_win_rate: float
    # The two counts `category_win_rate` is the ratio of, read from the same row: `wins / decided` equals the
    # rate. Counts every settled Polymarket market the wallet traded (it closed its position by selling out, or
    # the ...
    category_win_record: PickHolderCategoryWinRecord
    # The wallet's average entry price in the pick's canonical category, as a 0..1 fraction of $1 (0.98 is 98
    # cents). Its sample is the wallet's markets in that category that resolved to a winning side, of $20 or more
    # at a ...
    category_avg_price: float
    # The wallet's average entry price in the game or league `category_win_rate_game` names, as a 0..1 fraction of
    # $1: `category_avg_price` over that game's or league's markets only, under the same sample rules and the same
    # ...
    category_scope_avg_price: float
    # Where `category_win_rate` and `category_win_record` were measured, by the same name the pick's
    # `display_category` uses for it: for an esports pick the game (`LoL`, `CS2`, `Dota 2`, `Valorant`, `Call of
    # Duty`, `Honor of ...
    category_win_rate_game: str
    # Why `category_win_rate` is present or absent on a `display_holders` entry: `measured` (rate present),
    # `not_enough_data` (the wallet is below the settled-market floor of 5 in the category), or `unavailable` (the
    # ...
    category_win_rate_status: Literal["measured", "not_enough_data", "unavailable", "untracked"] | str
    # Whole UTC calendar days since this wallet's first trade, as an integer (271, not 271.0): the number of UTC
    # dates from the first trade's date to today, so a first trade at 23:00 UTC reads 1 an hour later. Every
    # wallet's ...
    wallet_age_days: int | None
    # True when the wallet's first trade was under 30 days ago. Stamped at serve time from the wallet's current
    # trader record, never frozen with the pick. The five badge fields are present together, and only for a wallet
    # that ...
    is_new_wallet: bool
    # Distinct markets this wallet has traded. Stamped at serve time from the wallet's current trader record,
    # never frozen with the pick. The five badge fields are present together, and only for a wallet that carries
    # at least ...
    markets_traded: int | None
    # True when the wallet has traded 10,000 or more distinct markets, the breadth floor 0xinsider uses to mark
    # automated wallets. It is a breadth rule, not proof of automation. Stamped at serve time from the wallet's
    # current ...
    is_bot: bool
    # The wallet's X handle from its Polymarket profile, normalized to 1-15 characters of [A-Za-z0-9_] with no
    # `@`. Link it as `https://x.com/<handle>`. Stamped at serve time from the wallet's current trader record,
    # never ...
    x_username: str | None
    # The wallet's edge over the price it paid in the pick's canonical category (`category`): how often the side
    # it bought won, minus the average price it paid, over its settled markets there at a known entry price ...
    category_price_edge: PickHolderPriceEdge
    # The same edge over the markets of the game or league `category_win_rate_game` names alone: the edge the pick
    # card prints beside a game or league win rate (for example `-17.1 pp` in the Premier League). Present only
    # ...
    category_scope_price_edge: PickHolderPriceEdge
    # Why there is no `category_price_edge` for a wallet with a measured rate, with the rule's figures when it has
    # them. Present only with `category_win_rate_status` = `measured`, and never beside `category_price_edge`. ...
    category_price_edge_hold: PickHolderPriceEdgeHold
    # Why there is no `category_scope_price_edge` beside a game or league rate, with the rule's figures when it
    # has them. Present only beside `category_win_rate_game`, and never beside `category_scope_price_edge`. Frozen
    # or ...
    category_scope_price_edge_hold: PickHolderPriceEdgeHold
    # What this wallet did on the pick's market after the pick was released, read from the fills, merges, splits
    # and redemptions 0xinsider stores. Sits beside the release `shares`, which never change. `state` is `held`,
    # ...
    after_release: PickHolderAfterRelease
    # Gross shares of the backed outcome this wallet held when the pick was released, from the same observation as
    # `other_outcome_shares`; `shares` is the figure the pick lists. Present on `display_holders` items only,
    # always ...
    backed_outcome_shares: float
    # Shares of the other outcome this wallet held when the pick was released, from the same observation as
    # `backed_outcome_shares`: 0 means it held none then. Beside `after_release.other_shares_change`, it says
    # whether the ...
    other_outcome_shares: float


class PickHolderCategoryWinRecord(TypedDict):
    """The two counts `category_win_rate` is the ratio of, read from the same row: `wins / decided` equals
    the rate. Counts every settled Polymarket market the wallet traded (it closed its position by
    selling out, or the market resolved) in the pick's canonical category (or in its game or league,
    when `category_win_rate_game` is present), at any position size; the counts are rebuilt daily, and
    are frozen with the pick or recomputed at serve time, as `category_win_rate_status` describes.
    Present only with `category_win_rate_status` = `measured`; absent otherwise and on payloads
    predating the field."""
    # Settled markets in the category that this wallet closed with a profit.
    wins: int
    # Settled markets in the category that this wallet closed with a profit or a loss. A market resolved at zero
    # realized P&L is in neither count.
    decided: int


class PickHolderPriceEdge(TypedDict):
    """Edge over the price paid in one category, game or league: how often the side a wallet bought won,
    minus the average price it paid, over its settled markets there at a known entry price
    (`every_size`). Probabilities throughout: edge -0.171 is -17.1 percentage points. A market bought on
    both sides counts by its shares: the winning side's share of the shares bought is its hit, the cost
    over those shares its price. Figures from the daily record rebuild."""
    # Settled markets at a known entry price that the edge is measured over (`every_size`).
    markets: int
    # Share of those markets whose bought side won, 0-1.
    hit_rate: float
    # Mean entry price paid over the same markets, 0-1. Its sample is these markets, so it can differ from
    # `category_avg_price` and `category_scope_avg_price`.
    avg_price: float
    # hit_rate minus avg_price, full precision.
    edge: float
    # True when the figures count every settled market of every size; false or absent when they count markets of
    # $20 or more (older or not yet recounted).
    every_size: bool


class _PickHolderPriceEdgeHoldRequired(TypedDict):
    # category_loss: the edge ranks, and the wallet's realized P&L over the same markets is zero or below.
    # too_few_markets: fewer than 30 counted markets. sample_mismatch: the share of the decided markets that made
    # money at ...
    hold: Literal["category_loss", "too_few_markets", "sample_mismatch", "no_markets"] | str


class PickHolderPriceEdgeHold(_PickHolderPriceEdgeHoldRequired, total=False):
    """An edge the holder row does not show, and why."""
    # The rule's figures, as a shown edge carries them. Omitted for no_markets, and for too_few_markets when the
    # wallet has fewer than 5 such markets.
    record: PickHolderPriceEdge


class _PickHolderAfterReleaseRequired(TypedDict):
    # End of the share-change window: the game's start once it has started, else `observed_at`. Trading during the
    # game does not count. Format: date-time.
    changes_through: str
    # True once the facts are stored, 72 hours after settlement; they no longer change.
    frozen: bool
    # When the facts were read, to the minute, or when they were stored. Format: date-time.
    observed_at: str
    # End of the redemption window: settlement plus 72 hours once stored, else `observed_at`. Format: date-time.
    redemptions_through: str
    # `held`: no change to its backed shares before the game. `added`: bought more. `reduced`: sold or merged
    # some. `exited`: left under one backed share. `hedged`: bought more of the other outcome than of the backed
    # one, ...
    state: Literal["held", "added", "reduced", "exited", "hedged", "switched", "redeemed", "unavailable"] | str


class PickHolderAfterRelease(_PickHolderAfterReleaseRequired, total=False):
    """What this wallet did on the pick's market after the pick was released, read from the fills, merges,
    splits and redemptions 0xinsider stores. Sits beside the release `shares`, which never change.
    `state` is `held`, `added`, `reduced`, `exited`, `hedged` or `switched` for the time between release
    and the game's start, then `redeemed` once the wallet redeemed backed shares after settlement,
    unless it switched. The state reads both outcomes: compare the release `backed_outcome_shares` and
    `other_outcome_shares` with `shares_after` and `other_shares_after`. Read `unavailable` as unknown,
    never as ..."""
    # Time of the wallet's latest fill, merge or split on either outcome in the change window. Absent when it made
    # none. Format: date-time.
    last_change_at: str
    # Net shares of the other outcome the wallet gained in the change window: positive when it bought the other
    # side.
    other_shares_change: float
    # When the wallet's latest redemption of backed shares settled. Present beside `redeemed_shares`. Format:
    # date-time.
    redeemed_at: str
    # Backed shares the wallet redeemed after the market settled, up to `redemptions_through`. Absent when it
    # redeemed none.
    redeemed_shares: float
    # The release `shares` plus `shares_change`, never below zero.
    shares_after: float
    # Net backed shares gained in the change window: bought, minus sold and merged, plus split. Negative when the
    # wallet cut its position.
    shares_change: float
    # Present only when `state` is `unavailable`. `read_failed`: the read failed or ran out of time, and a later
    # request can answer. `wallet_not_indexed` or `market_not_indexed`: 0xinsider stores no fills of that wallet
    # or on ...
    unavailable_reason: Literal["read_failed", "wallet_not_indexed", "market_not_indexed"] | str
    # The release `other_outcome_shares` plus `other_shares_change`, never below zero: the other outcome's shares
    # at the end of the change window. Absent when the release roster did not record the other outcome.
    other_shares_after: float


class _PickSportsContextRequired(TypedDict):
    # League or competition display name (e.g. "Premier League").
    league_name: str | None
    # League logo URL (provider-owned).
    league_logo: str | None
    # The team mapped to the market's YES outcome, or the game's first team when event_matchup is true. To lay the
    # two teams out in the game's order, read side_order.
    yes_team: PickSportsTeam | None
    # The team mapped to the market's NO outcome, or the game's second team when event_matchup is true.
    no_team: PickSportsTeam | None
    # Always present. True when the two teams are the parent-event match identity for a teamless binary leg (e.g.
    # a draw, totals, or prop market), not the market's own outcomes.
    event_matchup: bool


class PickSportsContext(_PickSportsContextRequired, total=False):
    """Provider-first sports context for a Pick of the Day market: team crests, league branding, and live
    score. Each team `logo` is a registered club crest or national flag as a same-origin path where one
    exists, and provider artwork otherwise."""
    # Provider-owned event taxonomy from Gamma eventMetadata, joined in league · serie · tournament order with
    # blanks and case-insensitive duplicates removed. A tennis qualifying match ends in ", Qualification",
    # including an ...
    competition_label: str
    # Provider game identifier (Polymarket Gamma gameId); omitted when the provider supplies none.
    game_id: int
    # Present only alongside event_matchup: the event team the binary leg is about (provider group_item_title
    # matched to a matchup team, e.g. Belgium for "Will Belgium win?"), i.e. the winner on a Yes resolution.
    # Omitted for ...
    event_subject_team: PickSportsTeam
    # Which of yes_team and no_team the game lists first, in Polymarket's order for the event (the order of its
    # title: the away team first in US leagues, the home team first in soccer). yes_first when yes_team is the
    # first ...
    side_order: Literal["yes_first", "no_first"] | str
    # The two teams as a single whole-game label, joined "<first> – <second>" (en-dash) in the game's order, the
    # order side_order names (e.g. "LA Clippers – Phoenix Suns"), so every pick on one game carries the same
    # title. ...
    matchup_title: str


class _PickSportsTeamRequired(TypedDict):
    # Team display label as it appears on the market outcome (e.g. "Portugal").
    label: str | None
    # The team's abbreviation in upper case (e.g. "POR"), the same on every market of the game. A competitor
    # Polymarket gives no abbreviation can carry its name here instead.
    short_label: str | None
    # The name to show for this team or competitor, the same on every surface (e.g. "UCF Knights", "Oklahoma City
    # Thunder", "Portugal"). `label` keeps the market outcome's own spelling.
    full_name: str | None
    # Provider team identifier (Polymarket /teams id).
    provider_id: int | None
    # Team crest or flag URL. Official NFL (32), WNBA (15), NBA (30), NHL (32), and MLB (30) club crests use same-
    # origin relative paths (`/api/sports/team-logos/{league}/{abbr}.svg?v=<content hash>`); resolve relative URLs
    # ...
    logo: str | None
    # True when artwork measurements show that the team mark needs a light plate on a dark background. Vendored
    # crest verdicts are tied to the exact asset bytes; provider artwork is measured by the teams sync. Always
    # sent; ...
    logo_mark_dark: bool
    # Team brand color as a hex string (provider-owned).
    color: str | None
    # Win-loss record as a display string (e.g. "12-4").
    record: str | None
    # Live or final score as a display string when the game is in play or settled.
    score: str | None
    # True when artwork measurements show that the team mark disappears on a white background and needs a dark
    # plate there: the light-background twin of logo_mark_dark. Vendored crest verdicts are tied to the exact
    # asset ...
    logo_mark_light: bool
    # True when logo_mark_dark and logo_mark_light are both measurements of this exact logo URL, so their false
    # means the mark is legible on that background. Every vendored crest is measured; a provider logo is measured
    # once ...
    logo_mark_measured: bool


class PickSportsTeam(_PickSportsTeamRequired, total=False):
    """A single sports team or competitor in a Pick of the Day market's sports context. Identity and score
    fields are provider-owned and nullable. The structured score fields (`sets`, `format`, `sets_won`)
    and the tennis fields (`headshot`, `headshot_revision`, `tour`) are backend-owned and are OMITTED
    rather than null when they do not apply, so a consumer must treat an absent key and a null the same
    way."""
    # Tennis player headshot URL, served same-origin. Present only for a tennis competitor the headshot resolver
    # matched; absent for team sports and for unmatched players, where `logo` stays the fallback.
    headshot: str
    # Tennis tour this competitor belongs to. Present for every tennis entry whether or not `headshot` resolved,
    # so a consumer can tell a tennis player with no photo from a non-tennis team. Absent for every other sport.
    # Only ...
    tour: Literal["atp", "wta", "itf"] | str
    # Per-set score cells for this side, in set order. Backend-owned: render these rather than parsing `score`.
    # Omitted entirely when the provider score is not a structured multi-set match or could not be parsed, so an
    # absent ...
    sets: list[ScoreCell]
    format: ScoreFormat
    # Completed sets won by this side. Present only when both sides expose the same set columns, so a partially
    # parsed scoreline reports no tally rather than a misleading one.
    sets_won: int
    # Optional monotonic photo revision for this tennis player, independent of the sports score revision. Legacy
    # stored photos start at zero. Successful new or changed image bytes advance it; source checks and attribution
    # ...
    headshot_revision: int
    # Optional latest retrieved ATP/WTA singles rank for this player. Absent for unranked, ambiguous, doubles,
    # expired, or unavailable identities. This is not rank at match time.
    ranking: TennisRanking


class _ScoreCellRequired(TypedDict):
    # Games won in this set.
    games: int


class ScoreCell(_ScoreCellRequired, total=False):
    """One side's score in a single set. The verbatim provider text stays on the team's `score` string;
    this is the parsed form."""
    # Tiebreak points won in this set. Omitted when the set had no tiebreak; absence and zero are different.
    tiebreak: int


# Shape the provider score string was parsed into. `two_side` is one aggregate per side (basketball `105-98`),
# `multi_set` is per-set columns (tennis `6-7(5-7), 6-0, 1-0`), `esports_series` is a maps/sets/format triplet
# (`000-000|2-0|Bo3`). Omitted when the score could not be parsed.
ScoreFormat = Union[Literal["two_side", "multi_set", "esports_series"], str]


class TennisRanking(TypedDict):
    """A provider-reported ATP/WTA singles rank with independent retrieval and expiry clocks. API-Tennis
    provides no ranking publication date. Retrieval time does not establish when the tour published the
    ranking."""
    # Provider-reported singles rank.
    rank: int
    # The player ranking tour.
    tour: Literal["atp", "wta"] | str
    # The standings provider.
    source: Literal["api_tennis"]
    # Successful snapshot retrieval time in UTC, not ranking publication date. Format: date-time.
    observed_at: str
    # UTC deadline after which clients must hide this rank, including when an older game or pick response remains
    # cached. Format: date-time.
    expires_at: str


class _ProofPendingPickSlotRequired(TypedDict):
    # Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling.
    pick_rank: int
    # The pick's stored release instant. Format: date-time.
    release_at: str
    # Recommended next read: 30 seconds ahead while pre-game proof is warming, one hour ahead for a post-kickoff
    # pending legacy row that only settlement can make readable. Schedule against it instead of polling. Format:
    # ...
    retry_at: str
    # Stable pick row identity as decimal text. Never use a quality rank as identity.
    pick_id: str
    # Compatibility release slot. No quality claim; historic scheduling order is retained.
    publication_order: int
    # Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    # original free slot.
    is_free_selection: bool
    # Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    # existing V1 clients keep parsing. Identify a pick by pick_id.
    supersedes_pick_id: str | None


class ProofPendingPickSlot(_ProofPendingPickSlotRequired, total=False):
    """One PUBLISHED same-day pick whose holder proof is not readable yet: its stable slot rank, the
    release and kickoff instants, and the instant before which a retry cannot succeed. Every item in
    `picks` carries its full required shape, so a pick that cannot meet it is listed here instead of
    being served with missing fields or a synthetic zero."""
    # The backed game's frozen kickoff instant; absent for a legacy row without one. Format: date-time.
    kickoff: str


class PotdEntryAuthorization(TypedDict):
    """Returned entry permission bound to the named market, token and outcome. Honor the immutable
    max_entry_price and expires_at, and quote a current executable book for the actual stake. The
    submitted order price must remain within the returned limit; fills may be lower. Fees are separate,
    and this grant does not guarantee liquidity, execution or positive expected value."""
    version: Literal[1]
    # Format: uuid.
    authorization_id: str
    # Identifier for the policy recorded with this authorization. It does not replace the returned max_entry_price
    # or expires_at. Existing grants retain their recorded values.
    policy_version: Literal[7, 8] | int
    condition_id: str
    token_id: str
    outcome_index: Literal[0, 1] | int
    # Canonical sport bucket, not display_category.
    category: str
    # Exact provider parent event ID, or provider event ID when no parent exists.
    canonical_event_id: str
    # Maximum authorized order price as an exact decimal string, excluding fees. Quote a current executable book
    # for the actual stake and keep the submitted order price at or below this bound. Actual fills may be lower;
    # this ...
    max_entry_price: str
    # Selected-token best ask from the recorded reference book at issuance. This is a reference quote, not the
    # authorized order-price limit; use max_entry_price for that limit.
    reference_best_ask: str
    reference_book_hash: str
    # Format: date-time.
    reference_book_at: str
    # Format: date-time.
    issued_at: str
    # Authorization expiry timestamp. Existing grants do not extend; an expired authorization cannot authorize a
    # new automated entry. Format: date-time.
    expires_at: str


class PickOfTheDayLockedPick(TypedDict):
    pick_rank: int
    required_tier: Literal["max"]


class _PickLeadBackerRequired(TypedDict):
    # Lead trader wallet address.
    address: str
    # Recorded provider display name.
    name: str | None
    # Trader grade recorded at publication.
    grade: str
    # Canonical sport of the recorded directional history.
    category: str
    # Provider-reported position value on the backed outcome at publication, in USD. It is the gross value on that
    # outcome and does not subtract shares the wallet held on the other outcome; see net_position_usd. It is not
    # the ...
    position_usd: float
    # Start time of the provider position fetch used at publication. This conservative observation clock precedes
    # completion; the position is not a live balance. Format: date-time.
    position_observed_at: str
    # Distinct directional events in the recorded category history.
    directional_event_count: int
    # Events with strictly positive native terminal P&L in the same frozen category sample as
    # directional_event_count, realized_pnl_usd and roi. Multiple market positions in one event contribute one
    # combined event result. ...
    profitable_event_count: int
    # Realized P&L over the recorded directional category sample, in USD. Excludes open positions and later
    # changes.
    realized_pnl_usd: float
    # Recorded entry basis of that directional sample, in USD; not a claim of complete trading costs or fees.
    entry_basis_usd: float
    # Realized P&L divided by recorded entry basis, as a fraction: 0.10 means 10%. This is a wallet statistic, not
    # a pick win probability.
    roi: float
    # Peak-to-trough realized P&L drawdown after each event result in the recorded sample, in USD. Excludes
    # intragame, unrealized, and account equity drawdown.
    max_realized_drawdown_usd: float
    # Timestamp when the directional history evidence was recorded, separate from the provider position snapshot
    # clock. Format: date-time.
    recorded_at: str


class PickLeadBacker(_PickLeadBackerRequired, total=False):
    """Recorded lead wallet facts on a full response when available. Position and category history are
    frozen at publication; they are not live balances or pick win probabilities."""
    # Net value of the lead's position toward the backed outcome at publication, in USD: shares held on the backed
    # outcome minus shares held on the other outcome of the same market, valued at the backed outcome's provider
    # ...
    net_position_usd: float


class _PickOfTheDayPublicSportsIdentityRequired(TypedDict):
    # True when yes_team and no_team are the parent game's two sides in display order, on a Yes/No market whose
    # own outcomes name no team (a draw, a total, a prop); they then say nothing about which side Yes backs. False
    # when ...
    event_matchup: bool


class PickOfTheDayPublicSportsIdentity(_PickOfTheDayPublicSportsIdentityRequired, total=False):
    """Display identity for the pick's game: the league and the two sides, with names, crests and records,
    and for a tennis player the headshot, tour and ranking. Sent on a pick whose sports identity
    resolved; absent otherwise. It carries no market, event or provider identifier. An image value that
    starts with / is a path relative to https://0xinsider.com."""
    # League crest: an absolute https URL, or a path relative to https://0xinsider.com for a crest 0xinsider
    # serves.
    league_logo: str
    # League or competition name.
    league_name: str
    no_team: PickOfTheDaySportsIdentityTeam
    # Which of yes_team and no_team the game lists first, the same value as sports_context.side_order:
    # Polymarket's order for the event (the order of its title: the away team first in US leagues, the home team
    # first in ...
    side_order: Literal["yes_first", "no_first"] | str
    yes_team: PickOfTheDaySportsIdentityTeam


class PickOfTheDaySportsIdentityTeam(TypedDict, total=False):
    """The side the market's Yes outcome names; when event_matchup is true, the parent game's first side in
    display order."""
    # Full display name of the team or player.
    full_name: str
    # Tennis player photo as a path relative to https://0xinsider.com, for example /api/tennis/headshots/...;
    # prefix that origin to fetch it. Absent when no photo is on file.
    headshot: str
    # Revision of the headshot image; it changes when the photo changes. Present only with headshot.
    headshot_revision: int
    # Display name of the team or player.
    label: str
    # Team crest: an absolute https URL, or a path relative to https://0xinsider.com for a crest 0xinsider serves.
    # Absent when no specific crest is on file.
    logo: str
    # True when the logo artwork disappears on a dark background. Sent only when true.
    logo_mark_dark: bool
    # True when the logo artwork disappears on a light background. Sent only when true.
    logo_mark_light: bool
    # True when logo_mark_dark and logo_mark_light were measured from this logo. Sent only when true; when absent,
    # their absence makes no claim about the artwork.
    logo_mark_measured: bool
    ranking: TennisRanking
    # Win-loss record as the provider reports it.
    record: str
    # Short display name, such as an abbreviation.
    short_label: str
    # Tennis tour of the player: atp, wta or itf. Sent for a tennis player whether or not a headshot is on file.
    tour: str


class _PickOfTheDayNoEntitledPicksRequired(TypedDict):
    # Only locked ranks are published for this account.
    state: Literal["none"]
    # Current product date in America/New_York (YYYY-MM-DD). Format: date.
    pick_date: str
    # Empty: no entitled proof-readable picks are returned.
    picks: list[PickOfTheDay]
    # Zero entitled proof-readable picks.
    pick_count: Literal[0]
    # Unauthorized unresolved published or scheduled ranks. Contains no game, provider identity, price, or
    # identifying clock. Pro may upgrade to Max to open these ranks.
    locked_picks: list[PickOfTheDayLockedPick]
    # Actionable status, including Upgrade to Max when only locked ranks are published.
    message: str
    # Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    # existing V1 clients keep parsing. Identify a pick by pick_id.
    supersedes_pick_id: str | None


class PickOfTheDayNoEntitledPicks(_PickOfTheDayNoEntitledPicksRequired, total=False):
    """A successful current-day entitlement response when only unauthorized ranks have published. It
    carries an empty pick set, identity-free locked ranks and an upgrade message. Selection IDs, game
    identity, prices and unauthorized clocks are absent. Any scheduled or proof-pending rows are
    entitled rows."""
    # Rank-ordered entitled selections that have not released. Every row retains release_at and kickoff;
    # unauthorized scheduled ranks appear only in identity-free locked_picks.
    scheduled_picks: list[ScheduledPickSlot]
    # The instant until which today's list of published picks can still grow: present while another pick can still
    # be added to the day, absent once the day is final. A later pick is possible, not promised. Format: date-
    # time.
    more_picks_until: str


class _GetPickOfTheDayResponseData3Required(TypedDict):
    pick_count: int
    # Format: date.
    pick_date: str
    picks: list[GetPickOfTheDayResponseData3PicksItem]
    state: str
    view: str


class GetPickOfTheDayResponseData3(_GetPickOfTheDayResponseData3Required, total=False):
    disclaimer: str
    locked_picks: list[GetPickOfTheDayResponseData3LockedPicksItem]
    proof_pending_picks: list[GetPickOfTheDayResponseData3ProofPendingPicksItem]
    scheduled_picks: list[GetPickOfTheDayResponseData3ScheduledPicksItem]
    # Format: date-time.
    more_picks_until: str


class GetPickOfTheDayResponseData3LockedPicksItem(TypedDict):
    pick_rank: int
    required_tier: str


class _GetPickOfTheDayResponseData3PicksItemRequired(TypedDict):
    is_free_selection: bool
    pick_id: str
    publication_order: int


class GetPickOfTheDayResponseData3PicksItem(_GetPickOfTheDayResponseData3PicksItemRequired, total=False):
    backed_price: float
    category: str
    clv_pct: float
    clv_status: str
    display_category: str
    event_slug: str
    game_ended: bool
    game_started: bool
    # The full pick's holder_count: the S and A grade wallets the pick lists on the backed side.
    # sharp_positioned_usd and backed_side_share count every grade the pick lists, so a pick that lists only B
    # grade wallets reads 0 ...
    holder_count: int
    matchup: str
    outcome: str
    pick_outcome_label: str
    polymarket_url: str
    # Format: date-time.
    release_at: str
    return_usd: float
    stake_usd: float
    token_id: str
    # The full pick's top_grade: the best S or A grade the pick lists on the backed side. Absent when the pick
    # lists no S or A grade wallet, for example a pick that lists only B grade wallets.
    top_grade: str
    unit_score: float
    # When the backed game starts (RFC3339 UTC): the full pick's kickoff. Format: date-time.
    kickoff: str
    # The full pick's backed_side_share: the Sharp side share the pick's page shows, the part of the graded
    # wallets' dollars in the market that sat on the backed side when the pick was selected, as a fraction from 0
    # to 1 ...
    backed_side_share: float
    # The full pick's sharp_positioned_usd: the Sharp positioned value the pick's page shows, the dollars the
    # pick's counted graded wallets held on the backed side, in USD, recorded for the pick and not updated after.
    sharp_positioned_usd: float
    # The full pick's sports_market_type.
    sports_market_type: str
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # every ...
    protocol_version: Literal["v1", "v2"] | str
    after_release_summary: GetPickOfTheDayResponseData3PicksItemAfterReleaseSummary
    current_price: float
    entry_authorization: PotdEntryAuthorization
    share_grades: Literal["s_a", "s_a_b"] | str
    rarity: Literal["sharp", "epic", "legendary", "mythic"] | str
    season: int
    season_label: str
    season_number: int
    season_year: int
    stake_units: float
    stake_units_display: str
    win_profit_units: float
    win_profit_units_display: str
    win_profit_usd: float
    win_profit_usd_display: str
    backing_status: Literal["active", "exited_pregame"] | str
    # Provider-observed live flag from the game's scoreboard (same source as /api/v1/games): true while the
    # provider reports the game in play, false when it reports the game not in play. Omitted when no scoreboard
    # carries a ...
    game_live: bool
    # Normalized provider match status from the game's scoreboard (same vocabulary as /api/v1/games
    # status.match_status). Omitted when no scoreboard carries a status; absence is unknown.
    game_status: Literal["scheduled", "in_progress", "halftime", "penalty_shootout", "delayed", "suspended", "final", "final_overtime", "final_shootout", "awarded", "forfeit", "not_necessary", "postponed", "cancelled", "unknown"] | str


class GetPickOfTheDayResponseData3PicksItemAfterReleaseSummary(TypedDict):
    holders_added: int
    holders_exited: int
    holders_hedged: int
    holders_reduced: int
    holders_switched: int
    backing_status: Literal["active", "exited_pregame"] | str


class _GetPickOfTheDayResponseData3ProofPendingPicksItemRequired(TypedDict):
    is_free_selection: bool
    pick_id: str
    pick_rank: int
    publication_order: int
    # Format: date-time.
    release_at: str
    # Format: date-time.
    retry_at: str
    supersedes_pick_id: str | None


class GetPickOfTheDayResponseData3ProofPendingPicksItem(_GetPickOfTheDayResponseData3ProofPendingPicksItemRequired, total=False):
    # Format: date-time.
    kickoff: str


class GetPickOfTheDayResponseData3ScheduledPicksItem(TypedDict):
    is_free_selection: bool
    # Format: date-time.
    kickoff: str
    pick_id: str
    pick_rank: int
    publication_order: int
    # Format: date-time.
    release_at: str
    supersedes_pick_id: str | None


class GetPickOfTheDayArchiveResponse(TypedDict):
    object: Literal["pick_of_the_day_archive"]
    data: PickOfTheDayArchive | PickOfTheDayArchiveSummary
    meta: ResponseMeta


class _PickOfTheDayArchiveRequired(TypedDict):
    # Published Pick of the Day selections that have not been withdrawn, newest first by pick_date and then
    # pick_rank within each product day. Withdrawn rows stay excluded after settlement.
    picks: list[PickOfTheDayArchiveEntry]
    # One entry per product day that has a published pick included in the archive, newest first, in the same order
    # as picks. Each carries that day's net units, accumulated in the same backend pass and behind the same ...
    days: list[PickOfTheDayArchiveDay]
    hit_rate: PickOfTheDayHitRate
    current_season: PickOfTheDaySeasonInfo
    drop_rates: PickOfTheDayTierDropRates
    seasons: list[PickOfTheDaySeasonRecord]


class PickOfTheDayArchive(_PickOfTheDayArchiveRequired, total=False):
    page: PickOfTheDayArchivePage
    season: PickOfTheDaySeasonInfo


class _PickOfTheDayArchiveEntryRequired(TypedDict):
    # The pick's local publication date (YYYY-MM-DD). Format: date.
    pick_date: str
    # Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling.
    pick_rank: int
    # Settlement outcome of the backed side; 'pending' until the market resolves.
    outcome: Literal["pending", "win", "loss", "void"] | str
    # Stable pick row identity as decimal text. Never use a quality rank as identity.
    pick_id: str
    # Compatibility release slot. No quality claim; historic scheduling order is retained.
    publication_order: int
    # Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    # original free slot.
    is_free_selection: bool
    # Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    # existing V1 clients keep parsing. Identify a pick by pick_id.
    supersedes_pick_id: str | None
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    season: int
    season_label: str
    season_year: int
    stake_units: float
    stake_units_display: str


class PickOfTheDayArchiveEntry(_PickOfTheDayArchiveEntryRequired, total=False):
    # When this selection was published, as RFC3339 UTC. Use this instant for publication feeds and timelines;
    # pick_date is the America/New_York product day, not a publication timestamp. Absent only for historical rows
    # whose ...
    published_at: str
    # Human-readable matchup (e.g. "Portugal vs. Uzbekistan").
    matchup: str
    # Frozen canonical sport bucket (e.g. "Basketball", "MMA", or "Soccer"). Existing semantics are unchanged;
    # presentation consumers should prefer display_category when present.
    category: str
    # Frozen public presentation category. Tennis uses the provider-verified ATP or WTA tour, including Wimbledon
    # and doubles; unknown tours retain Tennis. Every men's and women's cricket competition uses Cricket. Other
    # ...
    display_category: str
    # Provider (Polymarket Gamma) market thumbnail URL (markets.image); omitted (not null) when the market has no
    # image. Public regardless of the backed-side gate, so present for pending rows too.
    image_url: str
    # The backed side's outcome label. Omitted for a still-pending pick when the request is not from an
    # authenticated Pro key.
    pick_outcome_label: str
    # Recorded best S or A grade on the backed side in the public V1 compatibility projection. Omitted when
    # unavailable, including on a pick that lists no S or A grade wallet. Historical values remain recorded
    # snapshots.
    top_grade: str
    # Pre-formatted settlement status for display: "Win" / "Loss" / "Void" / "Pending" -- the outcome enum above
    # as a label, from the same formatter the pick payload's outcome_display uses. Convenience only; outcome is
    # the ...
    outcome_display: str
    # When outcome was LAST written to a settled value (RFC3339 UTC), the same instant the commitment ledger
    # publishes. It moves with a corrected market re-mapping an already-settled pick. Omitted (not null) for a
    # pending ...
    resolved_at: str
    # The stake this row was valued at, in USD: stake_units * 1000 since 2026-09-22 (1000 for 1u Sharp and earlier
    # flat-stake rows, 1500 for 1.5u Epic, 3500 for 3.5u Legendary, 10000 for 10u Mythic; flat 100 before ...
    stake_usd: float
    # Gross return of stake_usd on this resolved pick: a win returns stake_usd / backed_price and a loss returns
    # 0. A loss always returns 0 (the whole stake is lost regardless of price). The operand is published beside it
    # as ...
    return_usd: float
    # The same return on a literal $100 (a win returns 100 / backed_price, a loss 0), kept for compatibility: the
    # field predates stake_usd and its name promises the $100 basis. Present exactly when return_usd is.
    return_per_100: float
    # Pre-formatted return_usd as USD with cents: "$2,000.00". Present exactly when return_usd is -- it is
    # formatted from that already-gated value -- so it is omitted for a still-pending pick, a void, an unpriced
    # win, and any ...
    payout_display: str
    # Frozen price of the backed side (0..1) that return_usd and return_per_100 were computed from: on a win,
    # stake_usd / backed_price equals return_usd. It is the Polymarket CLOB order book midpoint at release, frozen
    # ...
    backed_price: float
    # Closing-line value toward the backed side, computed as (close / entry - 1) * 100. Omitted when the row is
    # gated, ineligible, or not measured.
    clv_pct: float
    # Backend-formatted signed CLV percentage, present exactly when clv_pct is present.
    clv_display: str
    # Entry operand of clv_pct: the frozen pick probability the close is compared against. It equals backed_price,
    # which CLV eligibility requires. Present exactly when clv_pct is.
    clv_entry_price: float
    # Close operand of clv_pct: the last valid Polymarket probability before the close bound (kickoff, or the
    # first instant the live feed reported the game in progress when that came earlier). Present exactly when
    # clv_pct is; ...
    clv_close_price: float
    # Whether CLV applies. A visible resolved pick published after kickoff is not_applicable.
    clv_applicability: Literal["applicable", "not_applicable"] | str
    # Backend-owned CLV text. A measured row names the entry, then the close, then the formula (close / entry - 1)
    # x 100 and its rounded result; otherwise it gives the reason CLV does not apply or is unavailable.
    clv_explanation: str
    # Exact backend CLV capture disposition for this visible row. Pending and terminal provider or quality
    # statuses are distinguishable; capture timestamps are never serialized, while a measured row's entry and
    # close prices ...
    clv_status: str
    # Backend-owned CLV evidence basis. Source-null price-match bases preserve unknown original provenance.
    # `historical_provider_nearby_price_match` requires a matching Polymarket point within five minutes before
    # publication.
    clv_basis: str
    # Net return for this pick in base units: (return_usd - stake_usd) / 1000, where 1u is $1,000 and each pick
    # stakes stake_units (1u Sharp and earlier flat-stake rows, 1.5u Epic, 3.5u Legendary, 10u Mythic). Omitted
    # when ...
    unit_score: float
    # Backend-formatted signed unit score, present exactly when unit_score is present.
    unit_score_display: str
    # The account or paid tier needed to open this unresolved rank.
    required_tier: Literal["account", "insider", "max"] | str
    # True for an unauthorized unresolved row. Game identity, category, image, publication clock and all backed
    # facts are omitted.
    backed_side_locked: bool
    # The single-pick read's backed_side_share for the same pick: the Sharp side share the pick's page shows, the
    # part of the graded wallets' dollars in the market that sat on the backed side when the pick was selected, as
    # a ...
    backed_side_share: float
    # The backed market's Polymarket condition_id, the one the single-pick read serves as
    # entry_authorization.condition_id. Present on every row whose backed side this key opens. Additive and
    # optional.
    condition_id: str
    # When the backed game starts (RFC3339 UTC): the start recorded with the pick. The single-pick read (GET
    # /api/v1/pick-of-the-day?pick_id=) serves the same instant unless the provider moved the game after
    # publication, ...
    kickoff: str
    # The single-pick read's sharp_positioned_usd for the same pick: the Sharp positioned value the pick's page
    # shows, the dollars the pick's counted graded wallets held on the backed side, in USD, recorded for the pick
    # and ...
    sharp_positioned_usd: float
    # The single-pick read's sharp_wallet_count for the same pick: S/A wallet count of the wallets the pick lists
    # on the backed side, in the public V1 compatibility projection. Absent where the single-pick read omits it
    # and ...
    sharp_wallet_count: int
    # The single-pick read's side_graded_usd for the same pick: those wallets' gross USD on the backed side when
    # the pick was selected, sent only beside side_graded_wallet_count and only when above zero. Not a live
    # balance or ...
    side_graded_usd: float
    # The single-pick read's side_graded_wallet_count for the same pick: every graded wallet holding the backed
    # side when the pick was selected, listed or not (S or A; S, A or B on picks selected from 2026-08-12 until
    # late ...
    side_graded_wallet_count: int
    # The backed market's Polymarket sports market type as recorded with the pick: moneyline, spreads, totals,
    # map_handicap, both_teams_to_score and others. Present when the row's backed side is open and the market
    # states a ...
    sports_market_type: str
    season_number: int
    win_profit_units: float
    win_profit_units_display: str
    win_profit_usd: float
    win_profit_usd_display: str


class _PickOfTheDayArchiveDayRequired(TypedDict):
    # The product day (YYYY-MM-DD). Format: date.
    date: str
    # Published picks on the day: wins + losses + void + pending.
    picks: int
    # Picks on the day that resolved as a win, counted by the same pass as hit_rate.wins, so the day entries sum
    # to the headline record.
    wins: int
    # Picks on the day that resolved as a loss, counted by the same pass as hit_rate.losses.
    losses: int
    # Picks on the day that resolved void: the market settled with no winner, or the game was suspended or
    # postponed and not completed within 72 hours of kickoff. A void is neither a win nor a loss and is not
    # staked, so it ...
    void: int
    # Picks on the day not yet resolved. A day whose picks are all pending is a real 0-0 day with pending > 0, not
    # a missing record.
    pending: int


class PickOfTheDayArchiveDay(_PickOfTheDayArchiveDayRequired, total=False):
    # Net units over the day's visible, valued, staked (win or loss) picks: the same population staked_usd runs
    # over. Omitted when the day has not scored -- every pick still pending or void, or a price-gated current row
    # -- ...
    unit_score: float
    # unit_score pre-formatted as signed units to two decimals (for example +1.24u or -2.00u), by the same
    # formatter the per-pick unit_score_display and hit_rate.unit_score_display use. Present exactly when
    # unit_score is; ...
    unit_score_display: str
    # Crown day (win) or Wipeout (loss) marker on a settled day (pending == 0) with at least 3 decided picks: win
    # when losses == 0 or valued net profit reaches +5.0u or more; loss when wins == 0 or valued net profit falls
    # to ...
    sweep: Literal["win", "loss"] | str


class _PickOfTheDayHitRateRequired(TypedDict):
    # Number of decided picks that won.
    wins: int
    # Number of decided picks that lost.
    losses: int
    # Number of decided picks (wins + losses); excludes void and pending.
    decided: int
    # Rolling hit rate as a percentage (wins / decided * 100, to 1 decimal); 0 when none are decided.
    pct: float
    # Number of picks that resolved void (excluded from the hit rate).
    void: int
    # Number of picks still pending resolution (excluded from the hit rate).
    pending: int
    # Base unit size in USD for the record's money figures: 1000 per unit (1u) since 2026-09-22 (100 before). Each
    # valued settled pick stakes stake_units * stake_usd (1u on Sharp and pre-2026-12-12 picks, 1.5u Epic, 3.5u
    # ...
    stake_usd: float
    # Cumulative profit (USD) over visible valued settled picks using each pick's stake_usd (stake_units * 1000):
    # a priced win pays pick_stake_usd/backed_price - pick_stake_usd, every visible loss pays -pick_stake_usd ...
    net_profit_usd: float
    # Total staked (USD), the sum of each visible valued settled pick's stake_usd (stake_units * 1000): every
    # visible loss and every priced win. Voids, unpriced wins and current non-Insider rows whose price is gated
    # are ...
    staked_usd: float
    # Return on the staked amount as a percentage (net_profit_usd / staked_usd * 100, to 1 decimal); 0 when
    # nothing is staked.
    roi_pct: float
    # Pre-formatted net profit for display, e.g. "+$100" / "-$40". Whole dollars, signed, round-then-signed so a
    # rounds-to-zero record reads "+$0" (never "-$0"). Convenience only; net_profit_usd is the source value.
    net_profit_display: str
    # Pre-formatted ROI for display, e.g. "+8.3%" / "-20.0%". One decimal, signed, round-then-signed so a rounds-
    # to-zero record reads "+0.0%" (never "-0.0%"). Convenience only; roi_pct is the source value.
    roi_display: str
    # Pre-formatted win rate for display, e.g. "92.3%". One decimal, unsigned. Convenience only; pct is the source
    # value.
    win_rate_display: str
    # Visible resolved archive rows with no CLV capture disposition yet.
    clv_pending: int
    # Visible resolved archive rows with a terminal non-measured CLV disposition.
    clv_unavailable: int
    # Aggregate CLV state. Counts remain available for mixed measured/pending/unavailable populations.
    clv_state: Literal["measured", "pending", "unavailable", "not_applicable", "none"] | str
    # Visible resolved archive rows with valid basis-specific CLV entry evidence. Known-source bases require CLOB
    # provenance; historical_provider_price_match instead requires source provenance to remain null and the latest
    # ...
    clv_eligible: int
    # Every visible resolved archive row, including post-kickoff picks. A price-gated current row is excluded
    # until its backed side becomes visible.
    clv_total: int
    # Eligible resolved public rows with a measured Polymarket CLOB close.
    clv_measured: int
    # Visible resolved rows published before kickoff. This is the CLV coverage denominator.
    clv_applicable: int
    # Visible resolved rows published after kickoff. These rows remain public but do not enter coverage.
    clv_not_applicable: int
    # Measured public rows where close is strictly greater than entry.
    clv_beats_close: int
    # Measured public rows where close exactly equals entry.
    clv_ties: int
    # Cumulative track-record series, one point per decided (win/loss) pick in ascending pick_date order (pending
    # and void picks add no point). A non-valued decided row carries cumulative profit forward while advancing hit
    # ...
    series: list[PickOfTheDayHitRateSeriesItem]
    priced_decided: int


class PickOfTheDayHitRate(_PickOfTheDayHitRateRequired, total=False):
    # Cumulative net return in stake units over the same valued win/loss population as net_profit_usd.
    unit_score: float
    # Backend-formatted signed cumulative unit score, for example "+1.25u". Omitted when no valued settled pick
    # contributes to the aggregate.
    unit_score_display: str
    # Measured divided by clv_applicable as a percentage. Omitted when clv_applicable is zero.
    clv_coverage_pct: float
    # Backend-formatted measured/clv_applicable coverage percentage.
    clv_coverage_display: str
    # Backend-owned coverage count text, including the excluded post-kickoff count.
    clv_coverage_explanation: str
    # Arithmetic mean of per-pick ratio CLV, (close / entry - 1) * 100. A cheap entry weighs more here than a
    # favorite, so the headline average is clv_avg_pp; this field is kept for continuity. Suppressed until at
    # least five ...
    clv_avg_pct: float
    # Backend-formatted signed average CLV percentage, present when clv_avg_pct is present.
    clv_avg_display: str
    # Arithmetic mean of the measured closing-line move in percentage points, (close - entry) * 100, so every pick
    # counts on the same scale. The headline CLV average. Covers the same measured rows as clv_avg_pct and is ...
    clv_avg_pp: float
    # Backend-formatted signed average in percentage points, for example "+0.4 pp"; a value that rounds to zero
    # reads "0.0 pp". Present when clv_avg_pp is present.
    clv_avg_pp_display: str
    edge_display: str
    edge_pp: float
    priced_in_display: str
    priced_in_pct: float


class PickOfTheDayHitRateSeriesItem(TypedDict):
    # The decided pick's publish date (YYYY-MM-DD). Format: date.
    date: str
    # Running cumulative profit (USD) through this pick using each pick's stake_usd (stake_units * 1000); valued
    # losses and priced wins are booked, while a non-valued decided row carries profit forward unchanged.
    net_profit_usd: float
    # Running rolling hit rate (wins / decided * 100, to 1 decimal) through this pick.
    hit_rate_pct: float


class PickOfTheDayArchivePage(TypedDict):
    has_more: bool
    limit: int
    next_cursor: str | None
    returned: int
    total: int


class PickOfTheDaySeasonInfo(TypedDict):
    # Format: date.
    ends_on: str
    season: int
    season_label: str
    season_year: int
    # Format: date.
    starts_on: str


class PickOfTheDayTierDropRates(TypedDict):
    # Format: date.
    as_of: str
    epic: float | None
    epic_count: int
    legendary: float | None
    legendary_count: int
    mythic: float | None
    mythic_count: int
    total_picks: int
    tier_stakes_active: bool
    sharp: float | None
    sharp_count: int


class _PickOfTheDaySeasonRecordRequired(TypedDict):
    decided: int
    drop_rates: PickOfTheDayTierDropRates
    # Format: date.
    ends_on: str
    losses: int
    net_profit_display: str
    net_profit_usd: float
    pending: int
    picks: int
    roi_display: str
    roi_pct: float
    season: int
    season_label: str
    season_year: int
    staked_usd: float
    # Format: date.
    starts_on: str
    void: int
    win_rate_display: str
    win_rate_pct: float
    wins: int
    clv_measured: int
    priced_decided: int
    small_sample: bool
    staked_display: str


class PickOfTheDaySeasonRecord(_PickOfTheDaySeasonRecordRequired, total=False):
    unit_score: float
    unit_score_display: str
    clv_avg_display: str
    clv_avg_pct: float
    clv_avg_pp: float
    clv_avg_pp_display: str
    edge_display: str
    edge_pp: float
    priced_in_display: str
    priced_in_pct: float


class _PickOfTheDayArchiveSummaryRequired(TypedDict):
    hit_rate: PickOfTheDayArchiveSummaryHitRate
    page: PickOfTheDayArchivePage
    picks: list[PickOfTheDayArchiveSummaryPicksItem]
    view: str
    current_season: PickOfTheDaySeasonInfo
    drop_rates: PickOfTheDayTierDropRates
    seasons: list[PickOfTheDaySeasonRecord]


class PickOfTheDayArchiveSummary(_PickOfTheDayArchiveSummaryRequired, total=False):
    """The archive with `view=summary`: `hit_rate` without its daily `series`, one short row per pick, and
    `page`. Page with `limit` and `cursor`; `view=full` returns every field of a row."""
    season: PickOfTheDaySeasonInfo


class _PickOfTheDayArchiveSummaryHitRateRequired(TypedDict):
    clv_applicable: int
    clv_beats_close: int
    clv_eligible: int
    clv_measured: int
    clv_not_applicable: int
    clv_pending: int
    clv_state: str
    clv_ties: int
    clv_total: int
    clv_unavailable: int
    decided: int
    losses: int
    net_profit_display: str
    net_profit_usd: float
    pct: float
    pending: int
    roi_display: str
    roi_pct: float
    stake_usd: float
    staked_usd: float
    void: int
    win_rate_display: str
    wins: int
    priced_decided: int


class PickOfTheDayArchiveSummaryHitRate(_PickOfTheDayArchiveSummaryHitRateRequired, total=False):
    clv_avg_display: str
    clv_avg_pct: float
    clv_avg_pp: float
    clv_avg_pp_display: str
    clv_coverage_display: str
    clv_coverage_explanation: str
    clv_coverage_pct: float
    unit_score: float
    unit_score_display: str
    edge_display: str
    edge_pp: float
    priced_in_display: str
    priced_in_pct: float


class _PickOfTheDayArchiveSummaryPicksItemRequired(TypedDict):
    is_free_selection: bool
    outcome: str
    # Format: date.
    pick_date: str
    pick_id: str
    publication_order: int
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    season: int
    season_label: str
    season_year: int
    stake_units: float
    stake_units_display: str


class PickOfTheDayArchiveSummaryPicksItem(_PickOfTheDayArchiveSummaryPicksItemRequired, total=False):
    backed_price: float
    backed_side_locked: bool
    clv_pct: float
    display_category: str
    matchup: str
    pick_outcome_label: str
    required_tier: str
    # The best S or A grade the pick lists on the backed side. Absent when it lists no S or A grade wallet, and on
    # a locked row.
    top_grade: str
    unit_score: float
    season_number: int


class GetPickOfTheDayStatsResponse(TypedDict):
    object: Literal["pick_of_the_day_stats"]
    data: PickOfTheDayStats | PickOfTheDayStatsSections
    meta: ResponseMeta


class _PickOfTheDayStatsRequired(TypedDict):
    categories: list[PickOfTheDayStatsBucket]
    days: list[PickOfTheDayStatsDay]
    hit_rate: PickOfTheDayHitRate
    market_expectations: PickOfTheDayMarketExpectations
    market_types: list[PickOfTheDayStatsBucket]
    months: list[PickOfTheDayStatsBucket]
    outcome_stats: PickOfTheDayOutcomeStats
    price_bands: list[PickOfTheDayStatsBucket]
    records: PickOfTheDayStatsRecords
    sports: list[PickOfTheDayStatsBucket]
    streaks: PickOfTheDayStatsStreaks
    tiers: list[PickOfTheDayStatsBucket]
    total_sides: list[PickOfTheDayStatsBucket]
    voids: list[PickOfTheDayStatsVoid]
    ask_comparison: PickOfTheDayAskComparison
    current_season: PickOfTheDaySeasonInfo
    drop_rates: PickOfTheDayTierDropRates
    seasons: list[PickOfTheDaySeasonRecord]
    rarities: list[PickOfTheDayStatsBucket]
    rarity_performance: list[PickOfTheDayStatsRarityPerformance]


class PickOfTheDayStats(_PickOfTheDayStatsRequired, total=False):
    season: PickOfTheDaySeasonInfo


class _PickOfTheDayStatsBucketRequired(TypedDict):
    clv_measured: int
    key: str
    label: str
    losses: int
    pending: int
    picks: int
    priced_decided: int
    settled: int
    small_sample: bool
    staked_usd: float
    void: int
    wins: int


class PickOfTheDayStatsBucket(_PickOfTheDayStatsBucketRequired, total=False):
    canonical_category: str
    clv_avg_display: str
    clv_avg_pct: float
    clv_avg_pp: float
    clv_avg_pp_display: str
    edge_display: str
    edge_pp: float
    net_profit_display: str
    net_profit_usd: float
    priced_in_display: str
    priced_in_pct: float
    roi_display: str
    roi_pct: float
    unit_score: float
    unit_score_display: str
    win_rate_display: str
    win_rate_pct: float


class _PickOfTheDayStatsDayRequired(TypedDict):
    # Format: date.
    date: str
    losses: int
    pending: int
    picks: int
    void: int
    wins: int


class PickOfTheDayStatsDay(_PickOfTheDayStatsDayRequired, total=False):
    net_profit_display: str
    net_profit_usd: float
    # Crown day (win) or Wipeout (loss) marker on a settled day (pending == 0) with at least 3 decided picks: win
    # when losses == 0 or valued net profit reaches +5.0u or more; loss when wins == 0 or valued net profit falls
    # to ...
    sweep: Literal["win", "loss"] | str
    unit_score: float
    unit_score_display: str


class PickOfTheDayMarketExpectations(TypedDict):
    # Format: date.
    as_of_date: str
    price_basis: str
    timezone: str
    windows: list[PickOfTheDayMarketExpectationsWindowsItem]


class PickOfTheDayMarketExpectationsWindowsItem(TypedDict):
    clv_avg_display: str | None
    clv_avg_pct: float | None
    clv_avg_pp: float | None
    clv_avg_pp_display: str | None
    clv_measured: int
    clv_missing: int
    expected_wins: float | None
    expected_wins_display: str | None
    # Format: date.
    from_date: str | None
    key: str
    label: str
    numeric_unavailable: bool
    priced_decided: int
    # Format: date.
    through_date: str
    units: float | None
    units_display: str | None
    units_z: float | None
    units_z_display: str | None
    unpriced_decided: int
    wins: int
    wins_z: float | None
    wins_z_display: str | None


class PickOfTheDayOutcomeStats(TypedDict):
    concentration: PickOfTheDayOutcomeStatsConcentration
    drawdown: PickOfTheDayOutcomeStatsDrawdown
    profit_factor: PickOfTheDayProfitFactor
    rolling: list[PickOfTheDayOutcomeStatsRollingItem]


class PickOfTheDayOutcomeStatsConcentration(TypedDict):
    positive_wins: int
    remaining_valued_decided: int
    removed_wins: int
    roi_without_top_wins_display: str | None
    roi_without_top_wins_pct: float | None
    target_wins: int
    top_wins_share_display: str | None
    top_wins_share_pct: float | None
    valued_decided: int


class PickOfTheDayOutcomeStatsDrawdown(TypedDict):
    completed_days: int
    current_days_below_peak: int | None
    current_drawdown_display: str | None
    current_drawdown_units: float | None
    days_below_peak: int | None
    excluded_days: int
    # Format: date.
    from_date: str | None
    longest_days_below_peak: int | None
    longest_recovery_days: int | None
    max_drawdown_display: str | None
    max_drawdown_units: float | None
    # Format: date.
    peak_date: str | None
    peak_net_profit_usd: float | None
    # Format: date.
    through_date: str | None


class PickOfTheDayProfitFactor(TypedDict):
    display: str | None
    gross_loss_usd: float | None
    gross_profit_usd: float | None
    state: Literal["empty", "measured", "no_losses", "numeric_unavailable"] | str
    value: float | None
    valued_decided: int


class PickOfTheDayOutcomeStatsRollingItem(TypedDict):
    # Format: date.
    from_date: str | None
    losses: int
    roi_display: str | None
    roi_pct: float | None
    # Format: date.
    through_date: str | None
    units: float | None
    units_display: str | None
    valued_decided: int
    win_rate_display: str | None
    win_rate_pct: float | None
    window_size: int
    wins: int


class _PickOfTheDayStatsRecordsRequired(TypedDict):
    sweeps: PickOfTheDayStatsRecordsSweeps


class PickOfTheDayStatsRecords(_PickOfTheDayStatsRecordsRequired, total=False):
    best_day: PickOfTheDayStatsDayRecord
    biggest_win: PickOfTheDayStatsPickPeak
    longest_losing_day_streak: PickOfTheDayStatsDayStreak
    longest_winning_day_streak: PickOfTheDayStatsDayStreak
    winning_days: PickOfTheDayStatsRecordsWinningDays
    worst_day: PickOfTheDayStatsDayRecord


class PickOfTheDayStatsDayRecord(TypedDict):
    # Format: date.
    date: str
    date_display: str
    losses: int
    net_profit_display: str
    net_profit_usd: float
    picks: int
    wins: int


class PickOfTheDayStatsPickPeak(TypedDict):
    category: str
    # Format: date.
    date: str
    date_display: str
    matchup: str
    net_profit_display: str
    net_profit_usd: float


class PickOfTheDayStatsDayStreak(TypedDict):
    days: int
    # Format: date.
    end_date: str
    net_profit_display: str
    net_profit_usd: float
    range_display: str
    # Format: date.
    start_date: str


class _PickOfTheDayStatsRecordsSweepsRequired(TypedDict):
    # Count of Crown days: settled days with at least min_decided decided picks where losses == 0 or valued net
    # profit reached +unit_threshold or more.
    clean_sweeps: int
    # Minimum decided (win or loss) picks required on a settled day before it can qualify as a Crown day or
    # Wipeout (3).
    min_decided: int
    # Count of Wipeouts: settled days with at least min_decided decided picks where wins == 0 or valued net profit
    # fell to -unit_threshold or worse.
    wipeouts: int
    # Absolute net-unit threshold (5.0) required for a non-sweep Crown day (>= +5.0u) or non-winless Wipeout (<=
    # -5.0u).
    unit_threshold: float


class PickOfTheDayStatsRecordsSweeps(_PickOfTheDayStatsRecordsSweepsRequired, total=False):
    latest_clean_sweep: PickOfTheDayStatsSweepEntry
    latest_wipeout: PickOfTheDayStatsSweepEntry


class _PickOfTheDayStatsSweepEntryRequired(TypedDict):
    # Format: date.
    date: str
    date_display: str
    losses: int
    wins: int


class PickOfTheDayStatsSweepEntry(_PickOfTheDayStatsSweepEntryRequired, total=False):
    # Net units for the day across valued decided picks. Omitted when the day has no valued picks.
    unit_score: float
    # Signed two-decimal net-unit string matching unit_score (for example +6.43u or -8.99u). Present exactly when
    # unit_score is.
    unit_score_display: str


class PickOfTheDayStatsRecordsWinningDays(TypedDict):
    flat: int
    losing: int
    settled: int
    winning: int
    winning_pct: float
    winning_pct_display: str


class _PickOfTheDayStatsStreaksRequired(TypedDict):
    longest_loss: int
    longest_win: int


class PickOfTheDayStatsStreaks(_PickOfTheDayStatsStreaksRequired, total=False):
    current: int
    current_day: int
    current_day_display: str
    current_display: str


class _PickOfTheDayStatsVoidRequired(TypedDict):
    # Format: date.
    pick_date: str
    pick_id: str
    pick_rank: int


class PickOfTheDayStatsVoid(_PickOfTheDayStatsVoidRequired, total=False):
    backed_price: float
    backed_side: str
    category: str
    matchup: str


class PickOfTheDayAskComparison(TypedDict):
    ask: PickOfTheDayPriceBasisReturn
    # Format: date.
    from_date: str | None
    from_date_display: str | None
    midpoint: PickOfTheDayPriceBasisReturn
    valued_decided: int
    # Format: date.
    through_date: str | None
    through_date_display: str | None


class PickOfTheDayPriceBasisReturn(TypedDict):
    roi_display: str | None
    roi_pct: float | None
    units: float | None
    units_display: str | None


class _PickOfTheDayStatsRarityPerformanceRequired(TypedDict):
    clv_beats_close: int
    clv_ties: int
    drop_count: int
    key: str
    label: str
    profit_factor: PickOfTheDayProfitFactor
    staked_display: str
    staked_usd: float
    streaks: PickOfTheDayStatsRarityPerformanceStreaks
    tier_stake_display: str
    tier_stake_units: float
    tier_stake_usd: float
    tier_stake_usd_display: str
    valued_wins: int


class PickOfTheDayStatsRarityPerformance(_PickOfTheDayStatsRarityPerformanceRequired, total=False):
    avg_win_profit_display: str
    avg_win_profit_usd: float
    avg_win_units: float
    avg_win_units_display: str
    biggest_win: PickOfTheDayStatsPickPeak
    drop_share_display: str
    drop_share_pct: float


class _PickOfTheDayStatsRarityPerformanceStreaksRequired(TypedDict):
    longest_loss: int
    longest_win: int


class PickOfTheDayStatsRarityPerformanceStreaks(_PickOfTheDayStatsRarityPerformanceStreaksRequired, total=False):
    current: int
    current_display: str


class _PickOfTheDayStatsSectionsRequired(TypedDict):
    sections: list[str]
    view: str
    current_season: PickOfTheDaySeasonInfo


class PickOfTheDayStatsSections(_PickOfTheDayStatsSectionsRequired, total=False):
    """The stats with `view=summary` or `sections`: only the named sections, listed in `sections`.
    `view=summary` names every section except `series`, `days`, `categories`, `months` and `voids`."""
    categories: list[PickOfTheDayStatsBucket]
    days: list[PickOfTheDayStatsDay]
    hit_rate: PickOfTheDayArchiveSummaryHitRate
    market_expectations: PickOfTheDayMarketExpectations
    market_types: list[PickOfTheDayStatsBucket]
    months: list[PickOfTheDayStatsBucket]
    outcome_stats: PickOfTheDayOutcomeStats
    price_bands: list[PickOfTheDayStatsBucket]
    records: PickOfTheDayStatsRecords
    series: list[PickOfTheDayStatsSectionsSeriesItem]
    sports: list[PickOfTheDayStatsBucket]
    streaks: PickOfTheDayStatsStreaks
    tiers: list[PickOfTheDayStatsBucket]
    total_sides: list[PickOfTheDayStatsBucket]
    voids: list[PickOfTheDayStatsVoid]
    ask_comparison: PickOfTheDayAskComparison
    drop_rates: PickOfTheDayTierDropRates
    season: PickOfTheDaySeasonInfo
    seasons: list[PickOfTheDaySeasonRecord]
    rarities: list[PickOfTheDayStatsBucket]
    rarity_performance: list[PickOfTheDayStatsRarityPerformance]


class PickOfTheDayStatsSectionsSeriesItem(TypedDict):
    # Format: date.
    date: str
    hit_rate_pct: float
    net_profit_usd: float


class GetPickOfTheDayLedgerResponse(TypedDict):
    object: Literal["pick_of_the_day_ledger"]
    data: PickOfTheDayLedger
    meta: ResponseMeta


class PickOfTheDayLedger(TypedDict):
    """The commitment ledger: every published pick, ascending, in the state its commitment is actually in.
    The counts are derived from entries in the same pass that builds it."""
    # One entry per published (pick_date, pick_rank), ascending by pick_date then pick_rank.
    entries: list[PickOfTheDayLedgerEntry]
    # Number of entries, all states included.
    entry_count: int
    # Entries committed to and not yet settled.
    sealed_count: int
    # Entries committed to and verifiable now.
    opened_count: int
    # Entries carrying no commitment, so provable by nothing: the honest size of the unprovable part of the
    # record. It only stops growing; no pick is ever retro-sealed.
    uncommitted_count: int


class _PickOfTheDayLedgerSealedEntryRequired(TypedDict):
    state: Literal["sealed"]
    # ET product day the pick belongs to (YYYY-MM-DD). Format: date.
    pick_date: str
    # Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling.
    pick_rank: int
    # sha256(canonical_json(payload) || nonce), lowercase hex, no 0x prefix. Publishable the moment the pick
    # releases: without the nonce it is not invertible.
    commitment_hash: str
    # The construction the hash was taken with, stated in the response so a verifier never has to guess the
    # serialization.
    commitment_algo: Literal["sha256(canonical_json(payload)||nonce)"]
    # When the hash was frozen. Always strictly before kickoff: a pick that reaches kickoff unsealed stays
    # unsealed forever, because a seal written after the game started would be a backdated proof. Format: date-
    # time.
    sealed_at: str
    # The pick's stable public page, `https://0xinsider.com/pick-of-the-day/picks/{pick_id}`. Format: uri.
    permalink: str
    # Stable pick row identity as decimal text. Never use a quality rank as identity.
    pick_id: str
    # Compatibility release slot. No quality claim; historic scheduling order is retained.
    publication_order: int
    # Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    # original free slot.
    is_free_selection: bool
    # Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    # existing V1 clients keep parsing. Identify a pick by pick_id.
    supersedes_pick_id: str | None
    # Explicit proof provenance: 1 retains historic eight-field canonical JSON; 2 binds stable pick_id and version
    # without pick_rank.
    commitment_version: Literal[1, 2] | int
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    season: int
    season_label: str
    season_year: int
    stake_units: float
    stake_units_display: str


class PickOfTheDayLedgerSealedEntry(_PickOfTheDayLedgerSealedEntryRequired, total=False):
    """An unresolved published pick. Carries only date, rank, hash, algorithm, seal instant and permalink.
    Kickoff and game identity are withheld; seal time remains public commitment provenance."""
    season_number: int


class _PickOfTheDayLedgerOpenedEntryRequired(TypedDict):
    state: Literal["opened"]
    # ET product day the pick belongs to (YYYY-MM-DD). Format: date.
    pick_date: str
    # Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling.
    pick_rank: int
    # sha256(canonical_json(payload) || nonce), lowercase hex, no 0x prefix. Publishable the moment the pick
    # releases: without the nonce it is not invertible.
    commitment_hash: str
    # The 32-byte nonce the hash was taken over, lowercase hex, no 0x prefix. Secret while the pick is live: a
    # pick payload is low entropy, so a published nonce on a live pick would hand out the backed side.
    commitment_nonce: str
    # The construction the hash was taken with, stated in the response so a verifier never has to guess the
    # serialization.
    commitment_algo: Literal["sha256(canonical_json(payload)||nonce)"]
    # When the hash was frozen. Always strictly before kickoff: a pick that reaches kickoff unsealed stays
    # unsealed forever, because a seal written after the game started would be a backdated proof. Format: date-
    # time.
    sealed_at: str
    # When outcome was LAST written to a settled value, or null when that instant is unknown. It moves with a
    # corrected market re-mapping an already-settled pick, while commitment_hash stays untouched -- which is how a
    # mirror ...
    resolved_at: str | None
    # The frozen provider kickoff in the canonical payload form: whole seconds, UTC, literal Z. This exact string
    # reappears inside payload.kickoff when the pick opens. Format: date-time.
    kickoff: str
    payload: PickOfTheDayCommitmentPayload
    # How the pick settled. Never pending: a pending pick is a sealed entry.
    outcome: Literal["win", "loss", "void"] | str
    # Why the site withdrew this pick from its track record, or null when the pick counts.
    # provider_game_cancelled: Polymarket marked the game Cancelled while the pick was pending.
    # published_after_kickoff: the pick was ...
    withdrawal_reason: Literal["provider_game_cancelled", "published_after_kickoff", None] | str | None
    # When the site withdrew this pick from its track record, or null when the pick counts. Set beside
    # withdrawal_reason by the same write and never without it, so a reader can tell a correction made after the
    # pick settled ...
    withdrawn_at: str | None
    # Frozen matchup, for a reader.
    matchup: str
    # Frozen canonical sport bucket (for example Basketball or MMA), not the exact public league identity; the
    # archive owns that.
    category: str
    # The pick's stable public page, `https://0xinsider.com/pick-of-the-day/picks/{pick_id}`. Format: uri.
    permalink: str
    # Stable pick row identity as decimal text. Never use a quality rank as identity.
    pick_id: str
    # Compatibility release slot. No quality claim; historic scheduling order is retained.
    publication_order: int
    # Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    # original free slot.
    is_free_selection: bool
    # Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    # existing V1 clients keep parsing. Identify a pick by pick_id.
    supersedes_pick_id: str | None
    # Explicit proof provenance: 1 retains historic eight-field canonical JSON; 2 binds stable pick_id and version
    # without pick_rank.
    commitment_version: Literal[1, 2] | int
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    season: int
    season_label: str
    season_year: int
    stake_units: float
    stake_units_display: str


class PickOfTheDayLedgerOpenedEntry(_PickOfTheDayLedgerOpenedEntryRequired, total=False):
    """A settled pick whose commitment is open: the nonce plus the exact payload the hash was taken over.
    Concatenate the payload bytes as received with the decoded nonce and sha256 them to reproduce
    commitment_hash."""
    season_number: int


class PickOfTheDayCommitmentPayloadV1(TypedDict):
    """The frozen identity of the pick, exactly as the hash was taken over it. Served byte for byte as it
    was hashed -- keys sorted by UTF-8 byte value, no insignificant whitespace -- so a verifier
    concatenates and hashes with nothing to reconstruct. Property order below is the wire order. The
    outcome is deliberately NOT part of it: surviving a corrected outcome unchanged is the case the
    commitment exists for. Worked example: ..."""
    # Frozen pre-game price of the backed side, 0..1, as the plain decimal text of the stored NUMERIC at full
    # stored precision, trailing zeros included. A string, never a number: a float round-trip would change the
    # bytes and ...
    backed_price: str
    # Provider condition id of the backed market.
    condition_id: str
    # Frozen provider kickoff, whole seconds, UTC, literal Z. Fixed precision, never a shortest-lossless
    # rendering. Format: date-time.
    kickoff: str
    # ET product day (YYYY-MM-DD). Format: date.
    pick_date: str
    # Index of the backed outcome within the market.
    pick_outcome_index: Literal[0, 1] | int
    # Frozen display label of the backed outcome.
    pick_outcome_label: str
    # 1-based daily slot.
    pick_rank: int
    # Provider platform. Always polymarket.
    platform: Literal["polymarket"]


class PickOfTheDayCommitmentPayloadV2(TypedDict):
    """Version 2 rank-free canonical payload: sorted nine keys, unchanged string escaping, exact decimal
    text and whole-second UTC kickoff. pick_id is decimal text; version is JSON integer 2."""
    # Frozen pre-game price of the backed side, 0..1, as the plain decimal text of the stored NUMERIC at full
    # stored precision, trailing zeros included. A string, never a number: a float round-trip would change the
    # bytes and ...
    backed_price: str
    # Provider condition id of the backed market.
    condition_id: str
    # Frozen provider kickoff, whole seconds, UTC, literal Z. Fixed precision, never a shortest-lossless
    # rendering. Format: date-time.
    kickoff: str
    # ET product day (YYYY-MM-DD). Format: date.
    pick_date: str
    # Index of the backed outcome within the market.
    pick_outcome_index: Literal[0, 1] | int
    # Frozen display label of the backed outcome.
    pick_outcome_label: str
    # Provider platform. Always polymarket.
    platform: Literal["polymarket"]
    # Stable pick row identity as decimal text. Never use a quality rank as identity.
    pick_id: str
    version: Literal[2]


# Select using the entry commitment_version, never implicit payload shape. All historic v1 hashes remain
# unchanged.
PickOfTheDayCommitmentPayload = Union[PickOfTheDayCommitmentPayloadV1, PickOfTheDayCommitmentPayloadV2]


class _PickOfTheDayLedgerUncommittedEntryRequired(TypedDict):
    state: Literal["uncommitted"]
    # ET product day the pick belongs to (YYYY-MM-DD). Format: date.
    pick_date: str
    # Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling.
    pick_rank: int
    # Always true: this pick has no commitment and never will.
    pre_commitment: Literal[True]
    # How the pick settled, or pending.
    outcome: Literal["pending", "win", "loss", "void"] | str
    # When outcome was LAST written to a settled value, or null when that instant is unknown. It moves with a
    # corrected market re-mapping an already-settled pick, while commitment_hash stays untouched -- which is how a
    # mirror ...
    resolved_at: str | None
    # The pick's market, side and price once it has settled; null while it is pending, and null for a settled pick
    # whose stored row lacks one of these columns. Not hashed: nothing was committed over these values, which is
    # ...
    payload: PickOfTheDayUncommittedPayload | None
    # The pick's stable public page, `https://0xinsider.com/pick-of-the-day/picks/{pick_id}`. Format: uri.
    permalink: str
    # Stable pick row identity as decimal text. Never use a quality rank as identity.
    pick_id: str
    # Compatibility release slot. No quality claim; historic scheduling order is retained.
    publication_order: int
    # Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    # original free slot.
    is_free_selection: bool
    # Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    # existing V1 clients keep parsing. Identify a pick by pick_id.
    supersedes_pick_id: str | None
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    season: int
    season_label: str
    season_year: int
    stake_units: float
    stake_units_display: str


class PickOfTheDayLedgerUncommittedEntry(_PickOfTheDayLedgerUncommittedEntryRequired, total=False):
    """A pick without a commitment, retained so the record cannot omit unprovable entries. Unresolved
    entries omit game identity; once resolved, matchup, category and payload become public. Existing
    opened canonical payload bytes and hashes are unchanged."""
    # Omitted while the pick is pending; once it settles, why the site withdrew it from its track record, or null
    # when the pick counts. provider_game_cancelled: Polymarket marked the game Cancelled while the pick was
    # pending. ...
    withdrawal_reason: Literal["provider_game_cancelled", "published_after_kickoff", None] | str | None
    # Omitted while the pick is pending; once it settles, when the site withdrew it from its track record, or null
    # when the pick counts. Set beside withdrawal_reason by the same write and never without it, so a reader can
    # ...
    withdrawn_at: str | None
    # Frozen matchup, for a reader.
    matchup: str
    # Frozen canonical sport bucket (for example Basketball or MMA), not the exact public league identity; the
    # archive owns that.
    category: str
    season_number: int


class PickOfTheDayUncommittedPayload(TypedDict):
    """A settled uncommitted pick's market, side and price. The same eight fields as
    PickOfTheDayCommitmentPayload, in the same key order, so a settled pick's side and price sit under
    payload whatever the entry's state. It is NOT a commitment: no hash was taken over it before the
    game, and it proves nothing about when the pick was made."""
    # Frozen pre-game price of the backed side, 0..1, as the plain decimal text of the stored NUMERIC at full
    # stored precision, trailing zeros included -- rendered exactly as the commitment payload renders it.
    backed_price: str
    # Provider condition id of the backed market.
    condition_id: str
    # Frozen provider kickoff, UTC, literal Z; null when no kickoff was frozen. Whole seconds render exactly as
    # the commitment payload does; a sub-second instant keeps its fraction rather than being truncated, since
    # nothing ...
    kickoff: str | None
    # ET product day (YYYY-MM-DD). Format: date.
    pick_date: str
    # Index of the backed outcome within the market.
    pick_outcome_index: Literal[0, 1] | int
    # Frozen display label of the backed outcome.
    pick_outcome_label: str
    # 1-based daily slot.
    pick_rank: int
    # Provider platform. Always polymarket.
    platform: Literal["polymarket"]


# One ledger entry. Read `state` to know which shape you have; the three are disjoint.
PickOfTheDayLedgerEntry = Union[PickOfTheDayLedgerSealedEntry, PickOfTheDayLedgerOpenedEntry, PickOfTheDayLedgerUncommittedEntry]


class _ListTrendingWalletsResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[TrendingWallet]
    has_more: bool
    meta: ResponseMeta


class ListTrendingWalletsResponse(_ListTrendingWalletsResponseRequired, total=False):
    # Opaque cursor for the next page; absent on the last page.
    next_cursor: str
    # Total ranked rows when the read model exposes a count; may be absent.
    total: int


class _TrendingWalletRequired(TypedDict):
    # Prefixed trader ID (`trd_...`).
    id: str
    address: str
    # 1-based rank within the full ranked set (stable across pages).
    rank: int
    # Real provider platform; surfaced, never coerced. Polymarket only.
    platform: Literal["polymarket"]
    # Polymarket weekly/monthly P&L for the wallet in USD, taken from Polymarket's canonical leaderboard (data-
    # api.polymarket.com/v2/leaderboard?time_period=week|month&sort_by=PNL). This is the ranking axis and the rows
    # are ...
    trending_pnl_usd: float
    window_markets_traded: int
    # Distinct in-window UTC trade days from our trades (0 if the winner is not in our DB).
    window_trade_days: int
    # The wallet's sports and esports realized P&L on each UTC day of the window, ascending, one point a day,
    # pnl_usd 0 on a day with none: the same in-scope realized day series the trader P&L endpoint serves. Empty
    # while ...
    daily_pnl_series: list[TrendingWalletDailyPnlSeriesItem]
    # `ready` when daily_pnl_series is served; an all-zero one is a wallet with no sports or esports P&L in the
    # window. `pending` when the wallet's sports and esports record does not carry its daily series yet, or the
    # wallet ...
    daily_pnl_series_status: Literal["ready", "pending"] | str


class TrendingWallet(_TrendingWalletRequired, total=False):
    username: str
    # Official Polymarket avatar URL (profileImage).
    profile_image_url: str
    # Both-sides cash volume over the window in USD, from Polymarket GET /v2/user-volume (volume_usdc). Omitted
    # when Polymarket served no volume for the wallet: an absent observation, never zero. Polymarket tracks volume
    # in ...
    window_volume_usd: float
    # Both-sides traded volume over the window in SHARES, from the Polymarket leaderboard row, whose own schema
    # states the figure is never USD. Omitted when the row carried none.
    window_volume_shares: float
    # All-time trader grade; a separate axis from streak_tier. A grade ranks realized profit on settled sports and
    # esports markets against other graded wallets (since 2026-10-22, the sports and esports share of the wallet's
    # ...
    grade: Literal["S", "A", "B", "C", "D", "F"] | str
    # Hot-streak tier (trailing-7d cross-sectional percentile). Omitted when there is no recent activity.
    streak_tier: Literal["hot", "rising", "neutral", "cooling", "cold"] | str
    # Additive (#29971): the wallet's sports and esports realized P&L in USD, the same figure as
    # pnl.in_scope.realized_pnl on GET /api/v1/trader/{address} and the 0xinsider profile's Sports P&L, as of the
    # board's last ...
    in_scope_realized_pnl: float
    # Deprecated since 2026-10-27 and never sent. It was Polymarket's net total P&L over every Polymarket market
    # of the wallet, and wallet figures cover sports and esports markets only (#29971). Read
    # in_scope_realized_pnl.
    all_time_pnl_usd: float
    # Deprecated since 2026-10-27 and never sent. It was the neg-risk conversion correction to the wallet-wide
    # all_time_pnl_usd (#29971). Its sports and esports part is inside in_scope_realized_pnl.
    pnl_correction: PnlCorrection
    all_time_score: float
    # Format: date-time.
    last_synced: str
    # Additive (since 2026-12-01, #37269): deterministic execution-mode classification over the wallet's settled
    # sports and esports $20+ sample markets. Present from 5 resolved sample markets; omitted when the wallet has
    # ...
    execution_mode: LeaderboardExecutionMode


class TrendingWalletDailyPnlSeriesItem(TypedDict):
    # Format: date.
    date: str
    pnl_usd: float


class ListLeaderboardLeaguesResponse(TypedDict):
    object: Literal["leaderboard_leagues"]
    data: LeaderboardLeagues
    meta: ResponseMeta


class LeaderboardLeagues(TypedDict):
    """Every league with a skill leaderboard, by sport: the league values GET
    /api/v1/leaderboard/sports/{sport} accepts."""
    # Grouped by sport, then most ranked wallets first.
    leagues: list[LeaderboardLeaguesLeaguesItem]
    # Wallets a league board's edge sort must rank, with no hold, for the league to be listed.
    min_ranked: int
    # Settled markets of $20 or more a wallet needs in a league to be on its board.
    min_resolved: int
    # When the league ranking last ran. It runs about once a day. Format: date-time.
    refreshed_at: str


class LeaderboardLeaguesLeaguesItem(TypedDict):
    # The canonical sport, for example Soccer or Esports.
    category: str
    # The league's display name.
    name: str
    # Wallets the league board's edge sort ranks with no hold; at least min_ranked.
    ranked_traders: int
    # The league slug, the board route's league parameter.
    slug: str
    # The sport slug, the board route's {sport}.
    sport: str
    # Wallets with at least min_resolved settled markets in the league and a trade in the last 180 days: the field
    # the league board ranks.
    total_traders: int


class GetSportLeaderboardResponse(TypedDict):
    object: Literal["sport_leaderboard"]
    data: SportLeaderboard
    meta: ResponseMeta


class SportLeaderboard(TypedDict):
    """One sport's skill leaderboard, or one league's. Every figure on a row is the wallet's record in this
    sport or league, except grade, the wallet's all-time grade, and volume (see volume_scope)."""
    # The latest time any wallet's record on this board was recomputed. The sport ranking reruns hourly, a league
    # ranking about once a day. null when the board has no rows. Format: date-time.
    as_of: str | None
    # The canonical sport the slug resolved to, for example Soccer or Basketball. null when no wallet has a record
    # under it; rows is then empty.
    category: str | None
    # The mean edge over every wallet in the field whose price_edge.status is ranked, held ones included: the
    # value each row's edge_skill is pulled toward. null when no wallet's edge is ranked.
    edge_average: float | None
    # The league this board ranks; null on a sport board.
    league: SportLeaderboardLeague1 | None
    # The requested limit after clamping to 1..100 (default 20). rows holds fewer when the board has fewer
    # wallets.
    limit: int
    # Settled markets of $20 or more a wallet needs in the sport or league to be on the board.
    min_resolved: int
    # The head of the board, in sort order. Every figure is the wallet's record in this sport or league, except
    # grade (all-time) and volume (see volume_scope).
    rows: list[SportLeaderboardRowsItem]
    # The order rows are in. edge: by edge_skill, with every wallet whose edge is not ranked, or is held, after
    # the ranked ones. pnl: by realized P&L in the sport or league. win_rate: by the Wilson lower bound of the win
    # rate.
    sort: Literal["edge", "pnl", "win_rate"] | str
    # The board's sport slug, for example soccer, basketball or esports. An alias in the path, such as nba or cs2,
    # reads as its sport's slug.
    sport: str
    # Wallets with at least min_resolved settled markets in the sport or league and a trade, in any market, in the
    # last 180 days: the field rows is the head of.
    total_traders: int
    # What each row's volume measures. sports_and_esports: the wallet's volume across all its sports and esports
    # markets, not this sport's or league's alone.
    volume_scope: Literal["sports_and_esports"]


class SportLeaderboardLeague1(TypedDict):
    # The league's display name.
    name: str
    # Wallets the league board's edge sort ranks with no hold.
    ranked_traders: int
    # The league's slug under its sport, for example premier-league or cs2.
    slug: str


class _SportLeaderboardRowsItemRequired(TypedDict):
    # Lowercase proxy wallet.
    address: str
    # What the wallet paid, USD, for the settled markets pnl counts. null when any of them has no stored cost,
    # never a partial sum.
    cost: float | None
    # Why sort=edge sets aside an edge whose status is ranked. category_loss: the wallet's realized P&L in this
    # sport or league is zero or below. record_incomplete: the wallet's stored sports and esports P&L runs more
    # than 5% ...
    edge_hold: Literal["category_loss", "record_incomplete"] | str | None
    # price_edge.edge pulled toward edge_average by the share of the record that is noise: a short record moves
    # most of the way to the average, a long one keeps nearly all of its own edge. The value sort=edge orders by
    # when ...
    edge_skill: float | None
    # The wallet's all-time grade, S to F, the one every route serves. It is led by realized profit across all of
    # the wallet's sports and esports markets, not this sport's or league's, so a wallet can lead a board on in-
    # sport ...
    grade: Literal["S", "A", "B", "C", "D", "F"] | str | None
    # trd_0x..., the id the trader routes accept.
    id: str
    # The wallet's last trade on a settled market of $20 or more in this sport or league. Format: date-time.
    last_category_trade_at: str | None
    # Markets n_resolved counts that settled at a realized loss. A market that broke even counts in neither wins
    # nor losses.
    losses: int
    # The wallet's settled markets of $20 or more in this sport or league; at least min_resolved.
    n_resolved: int
    # Provider platform. Always polymarket.
    platform: Literal["polymarket"]
    # Realized P&L, USD, across the markets n_resolved counts: this sport or league only, not the wallet's whole
    # record. The value sort=pnl orders by.
    pnl: float | None
    # Edge over the price paid in this sport or league: how often the side the wallet bought won, minus the
    # average price it paid. Probabilities throughout: edge 0.03 is 3 percentage points. A market bought on both
    # sides ...
    price_edge: SportLeaderboardRowsItemPriceEdge1 | None
    # 1-based position on this board under sort. A page of limit rows is the head of the board.
    rank: int
    # pnl / cost, a fraction: 0.12 is 12%. null when cost is null.
    roi: float | None
    # The wallet's Polymarket username; null when it has none.
    username: str | None
    # USD, measured as volume_scope says. On a sport board: the wallet's volume across all its sports and esports
    # markets, the profile's Volume traded, not this sport's alone. null on every league board row: no per-league
    # ...
    volume: float | None
    # wins / (wins + losses) in this sport or league, 0-1: 0.6 is 60%. null when no market was decided.
    win_rate: float | None
    # The lower bound of the 95% Wilson interval on win_rate, 0-1: the value sort=win_rate orders by, so a short
    # perfect record does not outrank a long strong one. null with win_rate.
    win_rate_wilson_lb: float | None
    # Markets n_resolved counts that settled at a realized profit.
    wins: int
    # Whether this row's figures take the wallet's latest settlements (#36089). A row whose state is behind keeps
    # its rank and its figures, dated by as_of.
    category_numbers: CategoryNumbers
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class SportLeaderboardRowsItem(_SportLeaderboardRowsItemRequired, total=False):
    # Additive (#37269; scoped per-sport or per-league since 2026-12-13, #38061): deterministic execution-mode
    # classification over the wallet's settled $20+ sample markets in this sport (or in the requested league when
    # league ...
    execution_mode: LeaderboardExecutionMode


class SportLeaderboardRowsItemPriceEdge1(TypedDict):
    # Mean entry price paid, 0-1.
    avg_price: float
    # hit_rate minus avg_price, full precision, before any shrink. edge_skill is the shrunk value.
    edge: float
    # The low end of edge's 95% range: edge minus 1.96 times the square root of avg_price * (1 - avg_price) /
    # markets. Not a sort key: sort=edge orders by edge_skill.
    edge_lower: float
    # Share of those markets whose bought side won, 0-1. A market bought on both sides adds the winning side's
    # share of the shares bought.
    hit_rate: float
    # Settled markets of $20 or more in this sport or league at a known entry price that the edge is measured
    # over.
    markets: int
    # Whether the edge ranks. ranked: at least 30 such markets, and the share of the decided ones that made money
    # at settlement within 10 points of the win rate here. too_few_markets: fewer than 30. sample_mismatch: that
    # ...
    status: Literal["ranked", "too_few_markets", "sample_mismatch"] | str


class _ListCategoryLeadersResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[CategoryLeader]
    has_more: bool
    meta: ResponseMeta


class ListCategoryLeadersResponse(_ListCategoryLeadersResponseRequired, total=False):
    next_cursor: str
    # Number of rows returned: up to three per category.
    total: int


class CategoryLeader(TypedDict):
    address: str
    # Format: date-time.
    as_of: str
    category: str
    # Empirical-Bayes posterior 95% lower confidence bound of the category calibration edge (always <=
    # edge_shrunk); falls back to the unshrunk 95% lower bound on rows awaiting recompute.
    edge_lower_bound: float | None
    grade: Literal["S", "A", "B", "C", "D", "F"] | str | None
    id: str
    independent_events: int
    n_resolved: int | None
    platform: Literal["polymarket"]
    pnl: float | None
    rank: int
    unresolved_events: int
    username: str | None
    win_rate: float | None
    # Whether n_resolved, win_rate and pnl take the wallet's latest settlements (#36089).
    category_numbers: CategoryNumbers
    # Empirical-Bayes shrunk pre-kickoff calibration edge pulled toward 0.0 across independent events; primary
    # ranking key when computed (null on rows awaiting recompute).
    edge_shrunk: float | None
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class _GetCategoryLeaderboardResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[CategoryLeader]
    has_more: bool
    meta: ResponseMeta


class GetCategoryLeaderboardResponse(_GetCategoryLeaderboardResponseRequired, total=False):
    next_cursor: str
    # Wallets in the full walk across every page: those in the category, under this request's active_within and
    # min_events, that clear the positive edge floor. The same on every page.
    total: int


class _SearchMarketsResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[MarketSearchResult]
    has_more: bool
    meta: ResponseMeta


class SearchMarketsResponse(_SearchMarketsResponseRequired, total=False):
    next_cursor: str
    # Total matching rows when the read model exposes a count; the key is absent when it does not.
    total: int


class _MarketSearchResultRequired(TypedDict):
    id: str
    condition_id: str
    title: str
    slug: str | None
    category: str | None
    # Provider platform. Always polymarket, or null when the row carries no stored value.
    platform: Literal["polymarket", None] | str | None
    # closed once Polymarket has closed trading or the market has resolved; active otherwise. The same rule labels
    # a market on markets/search, markets/explore and market/{condition_id}/snapshot.
    status: Literal["active", "closed"] | str


class MarketSearchResult(_MarketSearchResultRequired, total=False):
    event_slug: str


class _SearchContentResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[ContentSearchResult]
    has_more: Literal[False]
    meta: ResponseMeta


class SearchContentResponse(_SearchContentResponseRequired, total=False):
    # Omitted because content search is a bounded one-page result.
    next_cursor: str
    # Absent because content search is a bounded relevance result and does not run a count query.
    total: int


class ContentSearchResult(TypedDict):
    # Backend-owned stable editorial content identifier.
    content_id: str
    # Editorial content kind.
    kind: Literal["learn", "glossary", "comparison", "research", "strategy"] | str
    # Backend-owned content slug.
    slug: str
    # Editorial title.
    title: str
    # Search-result excerpt.
    excerpt: str
    # Canonical first-party content URL.
    url: str


class ListSettledMarketsResponse(TypedDict):
    # Format: date-time.
    complete_through: str
    data: list[SettledMarketData]
    has_more: bool
    meta: ResponseMeta
    next_cursor: str
    object: str


class MarketSettledData(TypedDict):
    """`market_settled` data, also the MarketSettled frame on GET /api/v1/stream: a sports or esports game
    market settled, sent once per settled state the first time 0xinsider records it. A market can settle
    in more than one state: a resolved UMA question row with no winner yet, the same row with the winner
    and payout ConditionalTokens paid on chain, and the condition row with the provider's payouts; each
    is its own event with its own settlement_id, except a state naming the winner an earlier event
    named, which is not sent."""
    # Polymarket condition ID of the market, lowercase.
    condition_id: str
    # The recorded state: one per market per settled state, never reused. Deduplicate on it, or on the event id.
    # Format: int64.
    settlement_id: int
    # Polymarket event (game) slug, or null when the market stores none.
    event_slug: str | None
    # Polymarket game ID for the event as a string, the game_id of GET /api/v1/games, or null when the market
    # stores none.
    game_id: str | None
    # The event slug league prefix (nba in nba-lal-gsw-2026-11-01), lowercase, read after a polyv2 copy prefix. A
    # PGA Tour golf slug starts with the year, so its markets are pga, from their series. null when neither names
    # a ...
    league: str | None
    # Polymarket sportsMarketType of the market (moneyline, spreads, totals, a prop type) verbatim, or null when
    # the market stores none.
    sports_market_type: str | None
    # Outcome names, each at its outcome index: settlement.payouts and settlement.winning_outcome_index index into
    # it. Empty when the market stores none; an outcome Polymarket labels blank is an empty string.
    outcomes: list[str]
    # Set on a Polymarket polyv2 copy of a game whose original event has a moneyline market: the original event
    # slug, which GET /api/v1/games serves. Such a copy reaches a webhook only when its settlement_filters name
    # its ...
    copy_of_event_slug: str | None
    # The settled state, the block GET /api/v1/games/{event_slug}/markets serves as settlement: status observed,
    # oracle_status resolved, settled true. On a resolved UMA question row, which carries no Polymarket payouts,
    # ...
    settlement: MarketSettledDataSettlement
    # The Polymarket protocol the market settles and redeems on, Gamma's market version: v1 (ConditionalTokens) or
    # v2 (the Protocol V2 modules: every market whose Gamma version reads v2, the polyv2 copies included). Read
    # from ...
    protocol_version: Literal["v1", "v2"] | str


class MarketSettledDataSettlement(TypedDict):
    """The settled state, the block GET /api/v1/games/{event_slug}/markets serves as settlement: status
    observed, oracle_status resolved, settled true. On a resolved UMA question row, which carries no
    Polymarket payouts, payouts, result and winning_outcome_index come from the payout ConditionalTokens
    reported on chain (null in an event sent before it paid; [500000, 500000] for a 50-50); the
    condition row that follows carries Polymarket's payouts, the same values, and is sent as its own
    event unless it names a winner already sent. observed_at is when 0xinsider first saw this state."""
    # Format: date-time.
    expected_settlement_time: str | None
    # Format: date-time.
    observed_at: str | None
    oracle_status: str | None
    payouts: list[int] | None
    proposed_answer: Literal["outcome_0", "outcome_1", "split", "too_early"] | str | None
    # Format: date-time.
    resolved_at: str | None
    result: Literal["outcome", "split", "partial"] | str | None
    settled: bool | None
    settlement_time_basis: str | None
    status: Literal["observed", "not_posed", "unavailable"] | str
    was_disputed: bool | None
    winning_outcome_index: int | None
    # Format: date-time.
    oracle_updated_at: str | None


# One GET /api/v1/markets/settled row: the market_settled webhook's data, MarketSettledData, protocol_version
# included. Kept as its own name for clients generated since SDK 0.45.0.
SettledMarketData = MarketSettledData


class _ExploreMarketsResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[ExploreEntry]
    has_more: bool
    facets: ExploreFacets
    meta: ResponseMeta


class ExploreMarketsResponse(_ExploreMarketsResponseRequired, total=False):
    next_cursor: str
    # Total matching visible entries after grouping. Present on the first page and omitted on cursor pages.
    total: int
    # When this response body was computed. Present whenever the body came from, or was just written to, the 60s
    # explore cache. Pair it with fresh_for_seconds to derive how much longer the body may be reused: ...
    computed_at: str
    # How long the body computed at computed_at is good for, in seconds. Deliberately not pre-subtracted: a cached
    # body cannot carry a number that changes while it sits in the cache. Excluded from the ETag validator.
    fresh_for_seconds: int


class ExploreGroup(TypedDict):
    type: Literal["group"]
    event_slug: str
    # The event's name: Polymarket's event title ("AFC Ajax vs. Getafe CF", "World Cup Winner"), else the event
    # page's stored header (the outright's title, or the matchup of the provider's teams). Only when neither can
    # be ...
    parent_title: str
    image: str | None
    # Provider platform. Always polymarket, or null when the row carries no stored value.
    platform: Literal["polymarket", None] | str | None
    category: str | None
    # Markets in the event cluster, ranked by volume with condition_id as the tie-breaker. The selected
    # representative is retained within the 12-market cap.
    markets: list[ExploreMarket]
    # Event-level traded volume in shares from Polymarket when available on any grouped market, otherwise the sum
    # of the grouped markets' volumes in shares. Null when unavailable. sort=volume does not order by it: a group
    # is ...
    rep_volume: float | None
    # Distinct wallets with a large trade on the group's top-volume market: the value of
    # markets[0].large_trade_distinct_wallets. A wallet count, not a trade count; each member's large_trade_count
    # is on its markets[] row. ...
    rep_large_trades: int | None
    # Deprecated spelling of rep_large_trades, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    # removed from V1 on that date; read rep_large_trades.
    rep_whales: int | None


class ExploreMarket(TypedDict):
    id: str
    condition_id: str
    # Non-empty market title.
    title: str
    # Provider-native market slug.
    slug: str | None
    # First-party market page slug used for internal links.
    url_slug: str | None
    image: str | None
    icon: str | None
    category: str | None
    # Provider platform. Always polymarket, or null when the row carries no stored value.
    platform: Literal["polymarket", None] | str | None
    # closed once Polymarket has closed trading or the market has resolved; active otherwise. The same rule labels
    # a market on markets/search, markets/explore and market/{condition_id}/snapshot.
    status: Literal["active", "closed"] | str
    # Polymarket's traded-volume figure for the market, as last stored: cumulative taker volume in shares, each
    # counted at its $1 settlement value, not the cash that changed hands (100 shares bought at $0.40 add 100, not
    # 40). ...
    volume: float | None
    liquidity: float | None
    # Canonical key since #16304 (Polymarket's noun is large trade); whale_trade_count is its deprecated spelling,
    # emitted beside it with the same value until its sunset on 2027-02-01 (#29352).
    large_trade_count: int | None
    # Deprecated spelling of large_trade_count, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    # removed from V1 on that date; read large_trade_count.
    whale_trade_count: int | None
    # Canonical key since #16304; whale_distinct_wallets is its deprecated spelling, emitted beside it with the
    # same value until its sunset on 2027-02-01 (#29352).
    large_trade_distinct_wallets: int | None
    # Deprecated spelling of large_trade_distinct_wallets, emitted beside it with the same value. Sunset
    # 2027-02-01 (#29352): removed from V1 on that date; read large_trade_distinct_wallets.
    whale_distinct_wallets: int | None
    # Canonical key since #16304; whale_total_usd is its deprecated spelling, emitted beside it with the same
    # value until its sunset on 2027-02-01 (#29352).
    large_trade_total_usd: float | None
    # Deprecated spelling of large_trade_total_usd, emitted beside it with the same value. Sunset 2027-02-01
    # (#29352): removed from V1 on that date; read large_trade_total_usd.
    whale_total_usd: float | None
    # Canonical key since #16304; whale_last_trade_at is its deprecated spelling, emitted beside it with the same
    # value until its sunset on 2027-02-01 (#29352). Format: date-time.
    large_trade_last_at: str | None
    # Deprecated spelling of large_trade_last_at, emitted beside it with the same value. Sunset 2027-02-01
    # (#29352): removed from V1 on that date; read large_trade_last_at. Format: date-time.
    whale_last_trade_at: str | None
    # Format: date-time.
    end_date: str | None
    # Format: date-time.
    created_at: str | None
    outcome_yes: str | None
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the YES outcome; null when unavailable
    # (e.g. unsynced markets).
    token_id_yes: str | None
    outcome_no: str | None
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the NO outcome; null when unavailable
    # (e.g. unsynced markets).
    token_id_no: str | None
    event_slug: str | None
    # Where graded money sits on the market, from -1 (all on NO) to 1 (all on YES): YES dollars minus NO dollars
    # over both. Graded money is the money of wallets graded S or A; a B grade wallet's money is not counted. On
    # an ...
    smart_score: float | None
    # Distinct wallets graded S or A holding either side of the market, the wallets smart_score counts, so a
    # position worth under $25 at a live price is not counted: 0 on a market held only by lower grades, B
    # included. Null ...
    smart_count: int | None
    # The outcome graded money (wallets graded S or A) leans toward RELATIVE TO THE PRICE: named only when the
    # graded money's share of a side sits at least 10 percentage points past that side's price-implied share, at
    # least ...
    smart_label: str | None
    # When the oldest stored smart-money wallet behind this split (smart_score, smart_count and smart_label) last
    # finished syncing. Graded wallets sync on different schedules, so this is often hours or days ago. Some
    # holdings ...
    sharp_money_as_of: str | None
    # Display label for the YES/outcome_index=0 side, enriched from provider outcome metadata when available.
    outcome_yes_label: str | None
    # Display label for the NO/outcome_index=1 side, enriched from provider outcome metadata when available.
    outcome_no_label: str | None
    # Provider-owned YES/outcome_index=0 identifier when available for trade-ticket wiring.
    outcome_yes_provider_id: int | None
    # Provider-owned NO/outcome_index=1 identifier when available for trade-ticket wiring.
    outcome_no_provider_id: int | None
    open_interest: float | None
    oi_change_pct: float | None
    price_points: list[list[float]] | None
    no_price_points: list[list[float]] | None
    last_price: float | None
    no_last_price: float | None
    change_pct_24h: float | None
    no_change_pct_24h: float | None
    # Backend-owned deterministic market discovery score used by the hot sort.
    discover_score: float | None
    score_components: ExploreMarketScoreComponents
    freshness: ExploreMarketFreshness
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # every ...
    protocol_version: Literal["v1", "v2"] | str


class ExploreMarketScoreComponents(TypedDict):
    volume_signal: float | None
    # Canonical key since #16304; whale_signal is its deprecated spelling, emitted beside it with the same value
    # until its sunset on 2027-02-01 (#29352).
    large_trade_signal: float | None
    # Deprecated spelling of large_trade_signal, emitted beside it with the same value. Sunset 2027-02-01
    # (#29352): removed from V1 on that date; read large_trade_signal.
    whale_signal: float | None
    liquidity_signal: float | None
    recency_signal: float | None
    # Canonical key since #16308; smart_money_signal is its deprecated spelling, emitted beside it with the same
    # value until its sunset on 2027-02-01 (#29352). Magnitude abs(smart_score) when smart_label names a supported
    # YES ...
    sharp_money_signal: float | None
    # Deprecated spelling of sharp_money_signal; emitted beside it with the same value. Sunset 2027-02-01
    # (#29352): removed from V1 on that date; read sharp_money_signal.
    smart_money_signal: float | None
    price_move_signal: float | None
    missing_price_penalty: float


class ExploreMarketFreshness(TypedDict):
    enrichment_status: Literal["available", "unavailable"] | str
    price_status: Literal["available", "unavailable"] | str


class ExploreStandalone(TypedDict):
    type: Literal["standalone"]
    market: ExploreMarket


ExploreEntry = Union[ExploreGroup, ExploreStandalone]


class ExploreFacets(TypedDict):
    categories: list[ExploreFacetValue]
    platforms: list[ExploreFacetValue]


class ExploreFacetValue(TypedDict):
    value: str
    label: str
    count: int


class _ListSmartMoneyFlowsResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[SmartMoneyFlowMarket]
    has_more: bool
    meta: ResponseMeta


class ListSmartMoneyFlowsResponse(_ListSmartMoneyFlowsResponseRequired, total=False):
    next_cursor: str
    total: int


class SmartMoneyFlowMarket(TypedDict):
    market: SmartMoneyFlowMarketMarket
    # Sharp-money flow aggregate for the market (canonical; smart_money is a deprecated byte-identical alias).
    sharp_money: SmartMoneyFlowSharpMoney
    # Deprecated alias of sharp_money; byte-identical. Sunset 2027-02-01 (#29352): removed from V1 on that date;
    # read sharp_money.
    smart_money: SmartMoneyFlowSharpMoney
    timeframe: str


class SmartMoneyFlowMarketMarket(TypedDict):
    id: str
    condition_id: str
    title: str | None
    slug: str | None
    category: str | None
    # Provider platform. Always polymarket, or null when the row carries no stored value.
    platform: Literal["polymarket", None] | str | None
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str
    # Trading closed on Polymarket.
    closed: bool
    # Terminal settlement outcome recorded.
    is_resolved: bool
    # NO side label (outcome index 1).
    outcome_no: str | None
    # YES side label (outcome index 0).
    outcome_yes: str | None
    # Market lifecycle status: active or closed.
    status: Literal["active", "closed"] | str


class SmartMoneyFlowSharpMoney(TypedDict):
    net_flow_usd: float
    direction: Literal["YES", "NO"] | str
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the net-flow direction outcome; null
    # when unavailable (e.g. unsynced markets).
    token_id: str | None
    # Canonical key since #16304 (Polymarket's noun is large trade); whale_trade_count is its deprecated spelling,
    # emitted beside it with the same value until its sunset on 2027-02-01 (#29352).
    large_trade_count: int
    # Deprecated spelling of large_trade_count, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    # removed from V1 on that date; read large_trade_count.
    whale_trade_count: int
    buy_volume_usd: float
    sell_volume_usd: float
    # Backed outcome label (team name, Over/Under, or Yes/No).
    outcome_label: str


class GetCoverageResponse(TypedDict):
    object: Literal["platforms"]
    data: Platforms
    meta: ResponseMeta


class Platforms(TypedDict):
    platforms: PlatformsPlatforms


class PlatformsPlatforms(TypedDict):
    polymarket: PlatformCapabilities


class PlatformCapabilities(TypedDict):
    grade: PlatformCapabilityStatus
    pnl: PlatformCapabilityStatus
    strategy: PlatformCapabilityStatus
    timeline: PlatformCapabilityStatus
    # The large-trade feed. Canonical key since #16304; whale_signal is its deprecated spelling, emitted beside it
    # with the same value until its sunset on 2027-02-01 (#29352).
    large_trades: PlatformCapabilityStatus
    # Deprecated spelling of large_trades, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    # removed from V1 on that date; read large_trades.
    whale_signal: PlatformCapabilityStatus
    suspicious_trades: PlatformCapabilityStatus
    # Deprecated spelling of suspicious_trades, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    # removed from V1 on that date; read suspicious_trades.
    insider_radar: PlatformCapabilityStatus
    market_snapshot: PlatformCapabilityStatus


# Every capability the API serves reports supported. The field names a per-capability status so a client can
# branch on coverage; no other value is emitted.
PlatformCapabilityStatus = Literal["supported"]


class _GetMarketHoldersResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[MarketHolder]
    has_more: bool
    # Holders matching the request's `outcome` and `min_grade` filters across every page.
    total: int
    market: MarketHoldersMarket
    scan: MarketHoldersScan
    totals: MarketHoldersTotals
    meta: ResponseMeta


class GetMarketHoldersResponse(_GetMarketHoldersResponseRequired, total=False):
    # Absent on the last page.
    next_cursor: str
    # When the daily pass behind the rows' category win records and price edges began: the oldest any row's record
    # or edge can be. A row whose wallet was recounted since carries its own, later `category_records_as_of`;
    # every ...
    category_records_as_of: str
    as_of: HoldersAsOf
    data_quality: DataQuality


class _MarketHolderRequired(TypedDict):
    # Composite `pos_<wallet>:<condition_id>:<outcome_index>`, the same id `GET /api/v1/positions` gives this leg.
    id: str
    # `trd_`-prefixed trader id, accepted by `GET /api/v1/trader/{address}`.
    trader_id: str
    # Lowercased proxy wallet.
    address: str
    # Polymarket's public display name from the same holder snapshot; null for a private wallet, which the
    # provider redacts at the source.
    name: str | None
    # The outcome this wallet nets to. A wallet holding both outcomes is listed once, on its net side; see
    # `other_outcome_shares`.
    side: Literal["YES", "NO"] | str
    # Polymarket CLOB token id (ERC1155 asset id, decimal string) for `side`; null when the market has no stored
    # token id.
    token_id: str | None
    # All-time trader grade. This route lists the S/A/B cohort only, the cohort a Pick of the Day draws its list
    # from: S and A grade wallets alone on picks from late November 2026.
    grade: Literal["S", "A", "B", None] | str | None
    # Net shares on `side`, from the complete provider scan. For a wallet holding both outcomes, its shares on
    # `side` minus `other_outcome_shares`.
    shares: float
    # What `shares` is worth, in USD: Polymarket's own currentValue for this leg. For a wallet holding both
    # outcomes it is scaled to the net shares, at Polymarket's per-share value for the same position, so it never
    # exceeds ...
    current_value_usd: float | None
    # The wallet's last recorded trade anywhere, null when unknown. Format: date-time.
    last_traded_at: str | None
    # Why `category_win_rate` is present or absent: `measured` (rate present), `not_enough_data` (under the floor
    # of 5 decided markets in the category), or `unavailable` (the market has no canonical category, or the read
    # ...
    category_win_rate_status: Literal["measured", "not_enough_data", "unavailable", "untracked"] | str
    # True when the wallet faces the $100 automated/MM directional floor (markets_traded >= 10,000 or
    # two_sided/market_maker/arbitrage_bot; confirmed MM/arb/two_sided are excluded at all sizes by ...
    is_bot_or_mm: bool | None
    # True when the wallet is excluded from directional S/A totals (two_sided/MM/arb bot or negative-pregame
    # in_play wallet). null on historical rosters stored before this field.
    excluded_from_directional_money: bool | None


class MarketHolder(_MarketHolderRequired, total=False):
    # Shares on the other outcome when the wallet holds both. Absent when the wallet is one-sided.
    other_outcome_shares: float
    # This wallet's win rate in the market's canonical category (`market.category`): the share of its settled
    # markets in that category (it closed its position by selling out, or the market resolved) whose realized P&L
    # closed ...
    category_win_rate: float
    # The two counts `category_win_rate` is the ratio of, from the same row: `wins / decided` equals the rate.
    # Every settled Polymarket market the wallet traded (it closed its position by selling out, or the market
    # resolved) ...
    category_win_record: MarketHolderCategoryWinRecord
    # The wallet's average entry price in the market's canonical category, as a 0..1 fraction of $1 (0.98 is 98
    # cents). Its sample is the wallet's markets in that category that resolved to a winning side, of $20 or more
    # at a ...
    category_avg_price: float
    # Where `category_win_rate` and `category_win_record` were measured: for an esports market the game (`LoL`,
    # `CS2`, `Dota 2`, `Valorant`, `Call of Duty`, `Honor of Kings`, `Mobile Legends: Bang Bang`, `Overwatch`,
    # `Rainbow ...
    category_win_rate_game: str
    # The wallet's edge over the price it paid in the market's canonical category (`market.category`), the figure
    # the event page's Top holders row and GET /api/v1/market/{condition_id}/top-holders print for this wallet,
    # from ...
    category_price_edge: PickHolderPriceEdge
    # The same edge over the markets of the game or league `category_win_rate_game` names alone. Present only
    # beside `category_win_rate_game`; otherwise, beside a game or league rate, `category_scope_price_edge_hold`
    # says ...
    category_scope_price_edge: PickHolderPriceEdge
    # Why there is no `category_price_edge` for a wallet with a measured rate, with the rule's figures when it has
    # them: the reason the page prints in place of the edge. Present only with `category_win_rate_status` = ...
    category_price_edge_hold: PickHolderPriceEdgeHold
    # Why there is no `category_scope_price_edge` beside a game or league rate, with the rule's figures when it
    # has them. Present only beside `category_win_rate_game`, and never beside `category_scope_price_edge`.
    category_scope_price_edge_hold: PickHolderPriceEdgeHold
    # When this wallet's category record was recounted, sent only when that is later than the payload's
    # `category_records_as_of`: a wallet's record is also recounted about an hour after its markets settle,
    # between daily ...
    category_records_as_of: str
    category_evidence: HolderCategoryEvidence
    # Whole UTC calendar days since this wallet's first trade, as an integer (271, not 271.0): the number of UTC
    # dates from the first trade's date to today, so a first trade at 23:00 UTC reads 1 an hour later. Every
    # wallet's ...
    wallet_age_days: int | None
    # True when the wallet's first trade was under 30 days ago.
    is_new_wallet: bool
    # Distinct markets the wallet has traded.
    markets_traded: int | None
    # True when the wallet is flagged as automated.
    is_bot: bool
    # The wallet's X handle without the @, when linked.
    x_username: str | None
    # The wallet's pre-game-only edge over the price it paid in `market.category` (settled markets entered before
    # scheduled start, `every_size`), matching what the event page prints before kickoff. Present with ...
    pregame_category_price_edge: PickHolderPriceEdge
    # Why there is no `pregame_category_price_edge` beside a measured rate, with the rule's figures when it has
    # them. Never sent beside `pregame_category_price_edge`.
    pregame_category_price_edge_hold: PickHolderPriceEdgeHold
    # The wallet's pre-game-only edge in the game or league `category_win_rate_game` names alone. Present only
    # beside `category_win_rate_game`; otherwise `pregame_category_scope_price_edge_hold` says why.
    pregame_category_scope_price_edge: PickHolderPriceEdge
    # Why there is no `pregame_category_scope_price_edge` beside `category_win_rate_game`, with the rule's figures
    # when it has them. Never sent beside `pregame_category_scope_price_edge`.
    pregame_category_scope_price_edge_hold: PickHolderPriceEdgeHold


class MarketHolderCategoryWinRecord(TypedDict):
    """The two counts `category_win_rate` is the ratio of, from the same row: `wins / decided` equals the
    rate. Every settled Polymarket market the wallet traded (it closed its position by selling out, or
    the market resolved) in the market's canonical category, at any position size, rebuilt daily.
    Present only with `category_win_rate_status` = `measured`."""
    # Settled markets in the category that this wallet closed with a profit.
    wins: int
    # Settled markets in the category that this wallet closed with a profit or a loss. A market resolved at zero
    # realized P&L is in neither count.
    decided: int


class _HolderCategoryEvidenceRequired(TypedDict):
    status: Literal["live", "insufficient", "stale", "unknown", "degraded"] | str


class HolderCategoryEvidence(_HolderCategoryEvidenceRequired, total=False):
    """Current category evidence, independent of the global grade. Pick of the Day stamps only the served
    display roster; frozen entry snapshots remain unchanged."""
    canonical_category: str
    skill: CategorySkill


class _MarketHoldersMarketRequired(TypedDict):
    # `mkt_`-prefixed market id.
    id: str
    condition_id: str
    title: str | None
    # The canonical category bucket `category_win_rate` is measured in.
    category: str | None
    outcome_yes: str | None
    outcome_no: str | None
    token_id_yes: str | None
    token_id_no: str | None
    # A settled market's roster is whatever the provider still lists as open; it empties as holders redeem.
    status: Literal["open", "closed", "resolved"] | str
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # every ...
    protocol_version: Literal["v1", "v2"] | str


class MarketHoldersMarket(_MarketHoldersMarketRequired, total=False):
    slug: str
    event_slug: str
    # Format: date-time.
    end_date: str


class MarketHoldersScan(TypedDict):
    # `cached`: the shared holder snapshot, at most 180 s old at compute time. `live`: the provider answered a
    # fresh complete walk for this compute.
    source: Literal["cached", "live"] | str
    # Always true on a served roster. An incomplete or unstable scan is a 503, never a partial list.
    complete: bool
    # When the provider walk that produced the holder population finished. Format: date-time.
    fetched_at: str | None
    # Every distinct wallet the complete walk saw with open shares, graded or not. The roster lists the graded
    # S/A/B subset.
    wallet_count: int


class MarketHoldersTotals(TypedDict):
    """Roster totals BEFORE any `outcome` or `min_grade` filter, so a page always knows the whole market it
    was cut from. The counts, shares and dollars count the directional S and A wallets, the graded
    money; the per-grade splits (yes_grades, no_grades, yes_grade_usd, no_grade_usd) keep the full S/A/B
    census. Directional leaves out an S or A row with `excluded_from_directional_money` true (a two-
    sided, market-making or arbitrage account, or an in-play specialist with a losing pre-game record),
    a wallet whose `other_outcome_shares` exceed its net `shares`, and, on an open market or an ..."""
    # Distinct directional S and A wallets with net exposure; a two-sided wallet counts once. B wallets are in
    # yes_grades.b and no_grades.b.
    graded_count: int
    # Directional S and A wallets netting YES. At most yes_grades.s + yes_grades.a, the census that also counts
    # the S and A wallets the totals leave out.
    yes_count: int
    # Directional S and A wallets netting NO. At most no_grades.s + no_grades.a, the census that also counts the S
    # and A wallets the totals leave out.
    no_count: int
    # The directional S and A wallets' net YES shares.
    yes_shares: float
    # The directional S and A wallets' net NO shares.
    no_shares: float
    # The rows' current_value_usd summed over the directional S and A wallets netting YES: a wallet holding both
    # outcomes counts at its net shares' value.
    yes_usd: float
    # The rows' current_value_usd summed over the directional S and A wallets netting NO: a wallet holding both
    # outcomes counts at its net shares' value.
    no_usd: float
    yes_grades: MarketHoldersSideGrades
    no_grades: MarketHoldersSideGrades
    # YES value by grade over the full S/A/B census: s + a is at least yes_usd and exceeds it when an S or A
    # wallet on YES is not directional; b is the B wallets' value, in no total.
    yes_grade_usd: MarketHoldersSideGradeUsd
    # NO value by grade over the full S/A/B census: s + a is at least no_usd and exceeds it when an S or A wallet
    # on NO is not directional; b is the B wallets' value, in no total.
    no_grade_usd: MarketHoldersSideGradeUsd


class MarketHoldersSideGrades(TypedDict):
    """Every rostered wallet netting one side by grade, B included: the full S/A/B census. That side's
    count in `totals` counts only the directional S and A wallets, so s + a is at least that count and
    can exceed it; b is the B wallets beside it, in no total (#36945, #38837)."""
    s: int
    a: int
    b: int


class MarketHoldersSideGradeUsd(TypedDict):
    """The rows' current_value_usd per grade on one side, over the full S/A/B census of the wallets netting
    it. That side's usd total in `totals` counts only the directional S and A wallets, so s + a is at
    least that total and can exceed it; b is the B wallets' value beside it, in no total (#36945,
    #38837). Before #36945 the total was s + a + b."""
    # USD held by S-grade wallets netting this side.
    s: float
    # USD held by A-grade wallets netting this side.
    a: float
    # USD held by B-grade wallets netting this side.
    b: float


class HoldersAsOf(TypedDict):
    """The instant a stored kickoff roster stands at, with each of its clocks (#34064). Present only on
    as_of=kickoff; every clock is before kickoff_at."""
    # Always kickoff.
    basis: Literal["kickoff"]
    # When the roster was computed and stored. Its grades, badges and category records were read at this instant.
    # Format: date-time.
    captured_at: str
    # The kickoff the roster stands at: the market's scheduled game start when the roster was stored, or its start
    # now when that moved earlier since. A game moved to a later start is captured again for the new one. Format:
    # ...
    kickoff_at: str
    # When the provider holder walk behind the holders and their shares finished, the same instant as
    # scan.fetched_at. It can be up to about 4 hours before kickoff. Format: date-time.
    population_fetched_at: str
    # snapshot: a complete holder walk, with the provider's display names. census: the pregame census, which keeps
    # no names, so every holder's name is null.
    population_source: Literal["snapshot", "census"] | str
    # When that walk started; null when its copy did not record it. Format: date-time.
    population_started_at: str | None


class GetMarketTopHoldersResponse(TypedDict):
    object: Literal["market_top_holders"]
    data: MarketTopHolders
    meta: ResponseMeta


class _MarketTopHoldersRequired(TypedDict):
    market: MarketHoldersMarket
    # The largest YES holders, by shares, up to `limit`.
    yes: list[MarketTopHolder]
    # The largest NO holders, by shares, up to `limit`.
    no: list[MarketTopHolder]
    totals: MarketTopHoldersTotals
    # `unavailable` when the wallet record read failed: `in_scope_realized_pnl`, `in_scope_volume` and
    # `strategy_type` are then null for every row because they were not read, not because they are unknown.
    profiles_status: Literal["available", "unavailable"] | str
    # `true` when this is the market's last sample, served after its 30 s window or at the 200 ms budget edge
    # while a refresh runs; `positions_as_of` is then at most 900 s old (or 3,600 s old before the game's listed
    # start). ...
    source_stale: bool


class MarketTopHolders(_MarketTopHoldersRequired, total=False):
    # When the daily pass behind the rows' category win records and price edges began: the oldest any row's record
    # or edge can be. A row whose wallet was recounted since carries its own, later `category_records_as_of`;
    # every ...
    category_records_as_of: str
    # When this holder sample was built. Format: date-time.
    computed_at: str
    # When Polymarket's holder board behind this sample was fetched: up to 120 s before `computed_at` on an open
    # market. Absent on a resolved market, whose sample reads no live board, and when the fetch stamp could not be
    # ...
    positions_as_of: str


class _MarketTopHolderRequired(TypedDict):
    # 1-based position on this outcome, by shares.
    rank: int
    # `trd_`-prefixed trader id, accepted by `GET /api/v1/trader/{address}`.
    trader_id: str
    # Lowercased proxy wallet.
    address: str
    # The wallet's display name; null when it shows none.
    name: str | None
    # All-time trader grade, S to F. Null for a wallet 0xinsider has not graded: this route lists every holder
    # whatever its grade.
    grade: Literal["S", "A", "B", "C", "D", "F", None] | str | None
    # Shares held on this outcome.
    shares: float
    # Polymarket's current value of this position, in USD. Null when the provider served none.
    current_value_usd: float | None
    # Average price paid for the shares still held, as a 0..1 fraction of $1. Null when the provider served none.
    avg_entry_price: float | None
    # Polymarket's realized P&L of this position (sells and redemptions), in USD. Null when the provider served no
    # economics for the row.
    position_realized_pnl: float | None
    # Polymarket's mark-to-market P&L of the shares still held, in USD. On a resolved market the mark is the
    # settlement price.
    position_unrealized_pnl: float | None
    # `position_realized_pnl` plus `position_unrealized_pnl`, in USD.
    position_total_pnl: float | None
    # The wallet's realized P&L on sports and esports markets, in USD, the figure on its 0xinsider profile. Null
    # until 0xinsider has computed the record, never 0 in its place, and null for every row when `profiles_status`
    # is ...
    in_scope_realized_pnl: float | None
    # The wallet's volume traded on sports and esports markets, in USD. Null under the same rule as
    # `in_scope_realized_pnl`.
    in_scope_volume: float | None
    # The wallet's stored trading-style label (see Wallet trading styles); null when it has none.
    strategy_type: str | None
    # The wallet's last recorded trade anywhere, null when unknown. Format: date-time.
    last_traded_at: str | None


class MarketTopHolder(_MarketTopHolderRequired, total=False):
    # Shares on the other outcome when the wallet holds both; the wallet is then listed on both sides. Absent when
    # it is one-sided.
    other_outcome_shares: float
    # This wallet's win rate in the market's canonical category (`market.category`): the share of its settled
    # markets in that category (it closed its position by selling out, or the market resolved) whose realized P&L
    # closed ...
    category_win_rate: float
    # The two counts `category_win_rate` is the ratio of, from the same row: `wins / decided` equals the rate.
    # Every settled Polymarket market the wallet traded (it closed its position by selling out, or the market
    # resolved) ...
    category_win_record: MarketHolderCategoryWinRecord
    # The wallet's average entry price in the market's canonical category, as a 0..1 fraction of $1 (0.98 is 98
    # cents). Its sample is the wallet's markets in that category that resolved to a winning side, of $20 or more
    # at a ...
    category_avg_price: float
    # Where `category_win_rate` and `category_win_record` were measured: for an esports market the game (`LoL`,
    # `CS2`, `Dota 2`, `Valorant`, `Call of Duty`, `Honor of Kings`, `Mobile Legends: Bang Bang`, `Overwatch`,
    # `Rainbow ...
    category_win_rate_game: str
    # Why `category_win_rate` is present or absent: `measured` (rate present), `not_enough_data` (the wallet is on
    # file and under the floor of 5 decided markets in the category), `untracked` (0xinsider has no record of the
    # ...
    category_win_rate_status: Literal["measured", "not_enough_data", "unavailable", "untracked"] | str
    # The wallet's edge over the price it paid in the market's canonical category (`market.category`), the figure
    # the event page's Top holders row prints for this wallet, from the same computation: how often the side it
    # ...
    category_price_edge: PickHolderPriceEdge
    # The same edge over the markets of the game or league `category_win_rate_game` names alone: the edge the page
    # prints beside a game or league win rate (for example `+1.7 pp` in CS2). Present only beside ...
    category_scope_price_edge: PickHolderPriceEdge
    # Why there is no `category_price_edge` for a wallet with a measured rate, with the rule's figures when it has
    # them: the reason the page prints in place of the edge (for example `too few markets`). Present only with ...
    category_price_edge_hold: PickHolderPriceEdgeHold
    # Why there is no `category_scope_price_edge` beside a game or league rate, with the rule's figures when it
    # has them. Present only beside `category_win_rate_game`, and never beside `category_scope_price_edge`.
    category_scope_price_edge_hold: PickHolderPriceEdgeHold
    # Whole UTC calendar days since this wallet's first trade, as an integer (271, not 271.0): the number of UTC
    # dates from the first trade's date to today, so a first trade at 23:00 UTC reads 1 an hour later. Every
    # wallet's ...
    wallet_age_days: int | None
    # True when the wallet's first trade was under 30 days ago.
    is_new_wallet: bool
    # Distinct markets the wallet has traded.
    markets_traded: int | None
    # True when the wallet is flagged as automated.
    is_bot: bool
    # The wallet's X handle without the @, when linked.
    x_username: str | None
    # When this wallet's category record was recounted, sent only when that is later than the
    # `category_records_as_of` beside the rows: a wallet's record is also recounted about an hour after its
    # markets settle, between daily ...
    category_records_as_of: str
    # The wallet's pre-game-only edge over the price it paid in `market.category` (settled markets entered before
    # scheduled start, `every_size`), matching what the event page prints before kickoff. Present with ...
    pregame_category_price_edge: PickHolderPriceEdge
    # Why there is no `pregame_category_price_edge` beside a measured rate, with the rule's figures when it has
    # them. Never sent beside `pregame_category_price_edge`.
    pregame_category_price_edge_hold: PickHolderPriceEdgeHold
    # The wallet's pre-game-only edge in the game or league `category_win_rate_game` names alone. Present only
    # beside `category_win_rate_game`; otherwise `pregame_category_scope_price_edge_hold` says why.
    pregame_category_scope_price_edge: PickHolderPriceEdge
    # Why there is no `pregame_category_scope_price_edge` beside `category_win_rate_game`, with the rule's figures
    # when it has them. Never sent beside `pregame_category_scope_price_edge`.
    pregame_category_scope_price_edge_hold: PickHolderPriceEdgeHold


class MarketTopHoldersTotals(TypedDict):
    # Holders in the YES sample, before `limit`. Equal to `sample_cap` means that many or more.
    yes_count: int
    # Holders in the NO sample, before `limit`.
    no_count: int
    # Shares summed over the YES sample.
    yes_shares: float
    # Shares summed over the NO sample.
    no_shares: float
    # The most holders the sample keeps per outcome (100).
    sample_cap: int


class GetMarketFlowResponse(TypedDict):
    object: Literal["market_flow"]
    data: MarketFlow
    meta: ResponseMeta


class MarketFlow(TypedDict):
    market: MarketFlowMarket
    # Outcome-aware flow from directional S and A graded large trades in the window (#36564, #36883, #39538),
    # excluding automated accounts flagged excluded_from_directional_money. BUY YES and SELL NO add net exposure;
    # BUY NO ...
    sharp_money: MarketFlowSharpMoney
    # Deprecated alias of sharp_money; byte-identical. Sunset 2027-02-01 (#29352): removed from V1 on that date;
    # read sharp_money.
    smart_money: MarketFlowSharpMoney
    timeframe: str


class MarketFlowMarket(TypedDict):
    id: str
    condition_id: str
    title: str
    slug: str | None
    category: str | None
    # Provider platform. Always polymarket, or null when the row carries no stored value.
    platform: Literal["polymarket", None] | str | None
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # every ...
    protocol_version: Literal["v1", "v2"] | str
    # NO side label (outcome index 1), such as the opposing team name on a moneyline or Under on a total.
    outcome_no: str | None
    # YES side label (outcome index 0), such as a team name on a moneyline or Over on a total.
    outcome_yes: str | None


class MarketFlowSharpMoney(TypedDict):
    """One market's outcome-aware large-trade flow in the window and its top graded positions: the shape of
    MarketFlow's sharp_money and of its deprecated alias smart_money."""
    net_flow_usd: float
    direction: Literal["YES", "NO", "NEUTRAL"] | str
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the net-flow direction outcome; null
    # when direction is NEUTRAL or when unavailable (e.g. unsynced markets).
    token_id: str | None
    # Canonical key since #16304 (Polymarket's noun is large trade); whale_trade_count is its deprecated spelling,
    # emitted beside it with the same value until its sunset on 2027-02-01 (#29352).
    large_trade_count: int
    # Deprecated spelling of large_trade_count, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    # removed from V1 on that date; read large_trade_count.
    whale_trade_count: int
    buy_volume_usd: float
    sell_volume_usd: float
    top_positions: list[MarketFlowSharpMoneyTopPositionsItem]
    # Timestamp of the oldest position snapshot behind top_positions: the live holder scan time when a cached
    # complete scan answered the market, or the minimum reconciled/sync clock over the published positions
    # otherwise. ...
    oldest_snapshot_as_of: str | None
    # Backed outcome label (team name, Over/Under, or Yes/No); null when direction is NEUTRAL (#39538).
    outcome_label: str | None


class MarketFlowSharpMoneyTopPositionsItem(TypedDict):
    id: str
    address: str
    username: str | None
    grade: Literal["S", "A", "B", "C", "D", "F", None] | str | None
    side: Literal["YES", "NO"] | str
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for this outcome; null when unavailable
    # (e.g. unsynced markets).
    token_id: str | None
    # The wallet's net position on side (YES shares minus NO shares, or the reverse) valued at the market's
    # current mark price (live holder value when a cached complete scan is warm, else one shared current mark
    # across all ...
    size_usd: float
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class GetMarketIntelResponse(TypedDict):
    object: Literal["market_intel"]
    data: MarketFlow
    meta: ResponseMeta


class _BatchGetMarketFlowBodyRequired(TypedDict):
    # Market condition IDs to resolve in input order.
    condition_ids: list[str]


class BatchGetMarketFlowBody(_BatchGetMarketFlowBodyRequired, total=False):
    # Lookback window used for flow and trade-count context.
    timeframe: Literal["1h", "4h", "24h", "7d"]


class BatchGetMarketFlowResponse(TypedDict):
    object: Literal["market_flow_batch"]
    data: list[BatchMarketFlowItem]
    meta: BatchResponseMeta


class _BatchMarketFlowItemRequired(TypedDict):
    # Zero-based request index. Duplicate inputs keep separate result rows.
    index: int
    input: str
    status: Literal["ok", "error"] | str


class BatchMarketFlowItem(_BatchMarketFlowItemRequired, total=False):
    data: MarketFlow
    error: ApiErrorBody


class BatchGetMarketCloseBody(TypedDict):
    # Market condition IDs (raw or mkt_-prefixed) to resolve in input order.
    condition_ids: list[str]


class BatchGetMarketCloseResponse(TypedDict):
    object: Literal["market_close_batch"]
    data: list[BatchMarketCloseItem]
    meta: BatchResponseMeta


class _BatchMarketCloseItemRequired(TypedDict):
    # Zero-based request index. Duplicate inputs keep separate result rows.
    index: int
    input: str
    status: Literal["ok", "error"] | str


class BatchMarketCloseItem(_BatchMarketCloseItemRequired, total=False):
    data: MarketClose
    error: ApiErrorBody


class MarketClose(TypedDict):
    """A market's stored closing line (#32517): Polymarket's price-history value for the last minute bucket
    ending at or before kickoff, read once after settlement and never recomputed."""
    # true when game_start_time has moved more than lookback_seconds from close_anchor_at since capture; large
    # trades on the market then carry no CLV. null without a stored row.
    anchor_stale: bool | None
    # Provider response contract version the value was read under.
    basis_version: str | None
    # When the close was stored. Bookkeeping only. Format: date-time.
    captured_at: str | None
    # The instant the close was measured at: the kickoff when it was captured. Write-once; null when no close row
    # is stored. Format: date-time.
    close_anchor_at: str | None
    # The field that supplied close_anchor_at, markets.game_start_time.
    close_anchor_source: str | None
    # Polymarket condition id.
    condition_id: str
    # The market's kickoff as stored now. Format: date-time.
    game_start_time: str | None
    # How far before the anchor the admitted bucket may start: 21600 (6 hours).
    lookback_seconds: int | None
    # Bucket width: 60 (minute grain) or 3600 (hour grain, for a market read more than about six days after
    # kickoff).
    observation_window_seconds: int | None
    # Start of the provider bucket the close is. The bucket ends at observed_at + observation_window_seconds, at
    # or before close_anchor_at. Format: date-time.
    observed_at: str | None
    # YES then NO when status is measured; empty otherwise.
    outcomes: list[MarketCloseOutcomesItem]
    # Provider endpoint and grain, e.g. polymarket_data_v2_prices_history@minute-window-v1.
    price_source: str | None
    # measured: outcomes carries the close. pending: no close is stored yet and the capture will still read the
    # market. unavailable: no close will be served; see unavailable_reason.
    status: Literal["measured", "pending", "unavailable"] | str
    # Set exactly when status is unavailable. no_observation_in_lookback, provider_empty_window,
    # provider_invalid_contract and capture_window_closed are the capture's own stored refusals;
    # no_game_start_time: the market has no ...
    unavailable_reason: Literal["no_observation_in_lookback", "provider_empty_window", "provider_invalid_contract", "capture_window_closed", "no_game_start_time", "not_one_sided_resolution", "not_captured", "close_token_mismatch", "anchor_stale", "outcome_unknown"] | str | None
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class MarketCloseOutcomesItem(TypedDict):
    # Closing price, 0 to 1, at full stored precision.
    close_price: float
    # true on the NO leg: 1 minus the stored YES price, never a second read.
    derived_from_yes: bool
    # The outcome's label.
    outcome: str | None
    # 0 is the YES leg, 1 the NO leg.
    outcome_index: int
    # CLOB token id of the outcome.
    token_id: str | None


class BatchGetMarketIntelResponse(TypedDict):
    object: Literal["market_intel_batch"]
    data: list[BatchMarketFlowItem]
    meta: BatchResponseMeta


class GetMarketSnapshotResponse(TypedDict):
    object: Literal["market_snapshot"]
    data: MarketSnapshot
    meta: ResponseMeta


class _MarketSnapshotRequired(TypedDict):
    market: MarketSnapshotMarket
    outcomes: list[MarketSnapshotOutcomesItem]
    liquidity: MarketSnapshotLiquidity
    sports: MarketSnapshotSports
    freshness: MarketSnapshotFreshness
    # How Polymarket's oracle settled or is settling this market, the block GET /api/v1/games/{event_slug}/markets
    # serves, read from the store of the market's event (a child event's market: its game's). It never waits for
    # ...
    settlement: MarketSnapshotSettlement
    # Polymarket's clarifications of this market, oldest post first: the notes it posts after trading begins on
    # how the market settles, quoted as published. Read from 0xinsider's mirror of Gamma GET /market-
    # clarifications, ...
    clarifications: list[MarketSnapshotClarificationsItem] | None


class MarketSnapshot(_MarketSnapshotRequired, total=False):
    # Price and spread trust metadata. Present only when expand=trust or expand[]=trust is requested.
    trust: MarketSnapshotTrust


class MarketSnapshotMarket(TypedDict):
    id: str
    condition_id: str
    provider: str
    title: str | None
    slug: str | None
    page_slug: str | None
    event_slug: str | None
    category: str | None
    # closed once Polymarket has closed trading or the market has resolved; active otherwise. The same rule labels
    # a market on markets/search, markets/explore and market/{condition_id}/snapshot.
    status: Literal["active", "closed"] | str
    description: str | None
    image: str | None
    # Polymarket series slug from the canonical identity row, null when unavailable. A sports series identifies a
    # league and must not be used as a per-matchup grouping key.
    series_slug: str | None
    # Always null. Deprecated (#24169): 0xinsider has never stored a value for this field. The key stays on the
    # wire until its sunset on 2027-02-01 (#29352), when it is removed; do not read it.
    market_type: str | None
    # Always null. Deprecated (#24169): 0xinsider stores no value for this field on a Polymarket market. The key
    # stays on the wire until its sunset on 2027-02-01 (#29352), when it is removed; do not read it. market.status
    # and ...
    market_result: str | None
    # Format: date-time.
    created_at: str | None
    # Format: date-time.
    end_date: str | None
    # Format: date-time.
    resolved_at: str | None
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class _MarketSnapshotOutcomesItemRequired(TypedDict):
    side: Literal["yes", "no"] | str
    label: str
    top_of_book: MarketSnapshotTopOfBook


class MarketSnapshotOutcomesItem(_MarketSnapshotOutcomesItemRequired, total=False):
    token_id: str
    # The outcome's display price, the probability Polymarket shows for it: the midpoint of the cached top of book
    # when the spread is at most 0.10, otherwise the token's last trade price. Omitted when neither is known, ...
    current_price: float


class _MarketSnapshotTopOfBookRequired(TypedDict):
    status: Literal["available", "unavailable"] | str
    source: str


class MarketSnapshotTopOfBook(_MarketSnapshotTopOfBookRequired, total=False):
    best_bid: float
    best_ask: float
    spread_bps: int
    # USD (price times size) on bids at or above the midpoint minus 0.02, from the whole book, rounded to the
    # cent. The props filter min_book_usd_within_2c compares the unrounded sums, which expand=quotes serves as ...
    bid_depth_usdc: float
    # USD (price times size) on asks at or below the midpoint plus 0.02, from the whole book, rounded to the cent.
    # The props filter min_book_usd_within_2c compares the unrounded sums, which expand=quotes serves as ...
    ask_depth_usdc: float
    # Set when status is unavailable. cache_miss: we hold no book for the outcome yet. On an open market this read
    # starts its live book, and a read 1 second later usually has it; on a closed market no book is started. ...
    reason: str


class MarketSnapshotLiquidity(TypedDict):
    source: str
    # Polymarket's traded-volume figure for the market, as last stored: cumulative taker volume in shares, each
    # counted at its $1 settlement value, not the cash that changed hands (100 shares bought at $0.40 add 100, not
    # 40). ...
    volume_usd: float | None
    liquidity_usd: float | None
    # Polymarket's taker volume over the 24 hours before volume_24h_as_of, in shares, each counted at its $1
    # settlement value, not the cash that changed hands (100 shares bought at $0.40 add 100, not 40). The name
    # ends in ...
    volume_24h_usd: float | None
    # When 0xinsider read volume_24h_usd from Polymarket; the figure covers the 24 hours before this time. Null
    # exactly when volume_24h_usd is null. Format: date-time.
    volume_24h_as_of: str | None
    # Always null. Polymarket snapshot prices come from outcome top-of-book midpoints.
    last_price: float | None


class _MarketSnapshotSportsRequired(TypedDict):
    status: Literal["fresh", "stale", "not_live", "unavailable"] | str
    source: str


class MarketSnapshotSports(_MarketSnapshotSportsRequired, total=False):
    live_match_key: str
    live_league_key: str
    # Live-score period and elapsed may be omitted when unavailable (older responses use null). A score entry may
    # omit full_name when it equals team; fall back to team. A score entry's side (home or away) is the provider's
    # ...
    live_score: MarketSnapshotSportsLiveScore
    reason: str


class MarketSnapshotSportsLiveScore(TypedDict, total=False):
    """Live-score period and elapsed may be omitted when unavailable (older responses use null). A score
    entry may omit full_name when it equals team; fall back to team. A score entry's side (home or away)
    is the provider's home/away designation of that team, omitted when the provider gives none; the
    order of scores states no side. Distinct aliases and score admission markers are preserved. For live
    esports, scores[].map_score retains an available pair through an update omitting both sides only
    within the same live map, series format and series totals. Map changes and final state follow
    current ..."""
    tennis_points: TennisPoints


class _TennisPointsRequired(TypedDict):
    source: Literal["api_tennis"]
    # API-Tennis match ID. This is not a Polymarket market or event ID.
    match_key: int
    # API-Tennis player IDs in the same first/second order as live_score.scores. These are not Polymarket team
    # IDs.
    player_keys: list[int]
    # Current-game point values in first/second order. Read strings, including A for advantage and numeric
    # tiebreak points. Missing points are not zero.
    points: list[str]
    # Orders only the tennis_points group for the same match. Never compare this with live_score.source_revision.
    source_revision: int
    # When 0xinsider observed these API-Tennis facts. This is not a timestamp from the court. Format: date-time.
    observed_at: str
    # Stop displaying the point group at this instant, even if the enclosing score remains fresh. The group
    # expires 30 seconds after observed_at. Format: date-time.
    expires_at: str
    # Current set number. Display points only while this matches the enclosing scoreboard, unless set_games is
    # present.
    set_number: int
    # Current-set games in first/second order. Display points only while these match the enclosing scoreboard,
    # unless set_games is present.
    games: list[int]


class TennisPoints(_TennisPointsRequired, total=False):
    """Optional current-game tennis facts from API-Tennis, aligned with live_score.scores display order.
    These facts have their own revision and expiry; Polymarket remains the source of sets, match status,
    period, and the outer live-score revision, except on ITF singles. Where Polymarket does not score
    the match, API-Tennis supplies the whole live_score, bound on both players' names, the tournament
    and the date. Where it does, its copy is read through a cache up to 300 seconds old; when the API-
    Tennis match bound to the game is further along the same sets, the sets and period are API-Tennis's,
    ..."""
    # The serving player in live_score.scores display order. Omitted when API-Tennis does not identify the server.
    serving_side: Literal["first", "second"] | str
    # API-Tennis games in every listed set, first set first, each in first/second order. Present only when
    # Polymarket publishes no score for the match (tennis doubles): display these as the set score, and discard
    # the group ...
    set_games: list[list[int]]


class MarketSnapshotFreshness(TypedDict):
    market_data: MarketSnapshotFreshness
    top_of_book: MarketSnapshotFreshness
    # Freshness requires the dedicated two-second post-publication marker to match the retained vintage and non-
    # invalidated data timestamp; timestamp presence alone is insufficient. as_of records compute start, so ...
    live_sports: MarketSnapshotFreshness
    # The clarifications mirror. as_of is its last read of Polymarket's whole listing; fresh within stale_after_s
    # (900); stale past it (reason listing_older_than_15m), when a clarification posted since may be missing; ...
    clarifications: MarketSnapshotFreshness


class MarketSnapshotTrust(TypedDict):
    """Price and spread trust metadata returned only when GET /api/v1/market/{condition_id}/snapshot
    includes expand=trust."""
    current_price: TrustMetadata
    spread_bps: TrustMetadata


class MarketSnapshotSettlement(TypedDict):
    """How Polymarket's oracle settled or is settling this market, the block GET
    /api/v1/games/{event_slug}/markets serves, read from the store of the market's event (a child
    event's market: its game's). It never waits for Polymarket: with nothing stored a settled market
    reads its recorded settlement, and any other reads status unavailable while the read starts.
    market.market_result stays null; read settlement.result."""
    # Format: date-time.
    expected_settlement_time: str | None
    # Format: date-time.
    observed_at: str | None
    oracle_status: str | None
    payouts: list[int] | None
    proposed_answer: Literal["outcome_0", "outcome_1", "split", "too_early"] | str | None
    # Format: date-time.
    resolved_at: str | None
    result: Literal["outcome", "split", "partial"] | str | None
    settled: bool | None
    settlement_time_basis: str | None
    status: Literal["observed", "not_posed", "unavailable"] | str
    was_disputed: bool | None
    winning_outcome_index: int | None
    # Format: date-time.
    oracle_updated_at: str | None


class MarketSnapshotClarificationsItem(TypedDict):
    clear_book: bool | None
    id: int
    # Format: date-time.
    posted_at: str | None
    text: str
    tx_hash: str | None


class GetMarketCandlesResponse(TypedDict):
    object: Literal["market_candles"]
    data: MarketCandles
    meta: ResponseMeta


class _MarketCandlesRequired(TypedDict):
    # Market condition id the candles were read for.
    condition_id: str
    # Bucketing granularity that produced these candles.
    resolution: Literal["5m", "1h", "1d", "1w"] | str
    # One entry per present provider token (YES first, then NO); empty when no tokens have been fetched yet.
    outcomes: list[OutcomeCandles]
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class MarketCandles(_MarketCandlesRequired, total=False):
    """Provider-first bucketed OHLC price candles for a market's outcome tokens (open and resolved
    markets): 5m and 1h from Polymarket Data API /v2/prices-history spliced with sub-second live CLOB
    OHLC bars, 1d and 1w from stored daily history plus open-market live 1d CLOB bars."""
    # 5m and 1h only: the first bucket start the read covers, unix seconds. Every candle has t at or after it.
    # Format: int64.
    window_start: int
    # 5m and 1h only: the end of the covered window, unix seconds, exclusive. Every candle has t before it. A
    # bucket inside the window with no candle had no Polymarket price; nothing is filled in. Format: int64.
    window_end: int
    # 5m and 1h only: newest live CLOB observation or Data API /v2/prices-history backfill instant behind the
    # series. Format: date-time.
    observed_at: str


class _OutcomeCandlesRequired(TypedDict):
    # Provider CLOB token id the candles were read for.
    token_id: str
    # Which token this series prices: YES is the market's first outcome, NO its second. The outcome's name is
    # label on the same token_id in outcomes[] of GET /api/v1/market/{condition_id}/snapshot: a team or player on
    # a ...
    outcome: Literal["YES", "NO"] | str
    # OHLC candles for this outcome token, ascending by bucket start.
    candles: list[Candle]


class OutcomeCandles(_OutcomeCandlesRequired, total=False):
    """One outcome token's bucketed candle series."""
    # 1d and 1w only: bucket-start unix timestamp (seconds) of the newest candle in candles. Omitted when candles
    # is empty and on 5m and 1h.
    series_through: int
    # 1d and 1w only when to is omitted: true when stored daily snapshots lag or leave a multi-day gap before
    # yesterday UTC (on an open market, even when live_clob bars are spliced onto the tail) or end before the day
    # prior ...
    stale: bool
    # Present only beside stale=true, naming why the stored daily curve is behind or has a gap.
    stale_reason: Literal["snapshot_lag"]


class _CandleRequired(TypedDict):
    # Bucket-start unix epoch (seconds): the five-minute or hour boundary for 5m and 1h, UTC midnight for 1d, the
    # ISO-week Monday's UTC midnight for 1w. Format: int64.
    t: int
    # Open price in provider [0, 1] units (first observed point in the bucket).
    o: float
    # High price in provider [0, 1] units (max observed in the bucket).
    h: float
    # Low price in provider [0, 1] units (min observed in the bucket).
    l: float
    # Close price in provider [0, 1] units (last observed point in the bucket).
    c: float


class Candle(_CandleRequired, total=False):
    """One bucketed OHLC price candle. Prices are in provider [0, 1] units: truncated to 4 decimals at 1d
    and 1w, unrounded at 5m and 1h. basis names the candle's provenance: provider_bucket is Polymarket's
    historical bucket price, live_clob is aggregated from live CLOB quotes and trades with real intra-
    bucket open/high/low/close wicks, and provisional_minutes is built from Polymarket's 60-second
    prices."""
    # Present on 5m and 1h candles and on open-market 1d/1w candles enriched with live CLOB ticks; absent on
    # stored-only 1d and 1w candles. provider_bucket: Polymarket's historical five-minute or hourly bucket from
    # Data API ...
    basis: Literal["provider_bucket", "provisional_minutes", "live_clob"] | str


class GetMarketCloseResponse(TypedDict):
    object: Literal["market_close"]
    data: MarketClose
    meta: ResponseMeta


class GetClvResponse(TypedDict):
    object: Literal["clv"]
    data: Clv
    meta: ResponseMeta


class Clv(TypedDict):
    # Polymarket condition id.
    condition_id: str
    # measured: clv carries the figures. in_play: placed_at is at or after kickoff, so the pre-game close does not
    # grade it. pending: no close is stored yet. unavailable: no close will grade it; see unavailable_reason.
    status: Literal["measured", "in_play", "pending", "unavailable"] | str
    # Set exactly when status is unavailable: the close's own unavailable_reason (GET
    # /api/v1/market/{condition_id}/close), or anchor_stale when kickoff moved more than six hours after the close
    # was captured.
    unavailable_reason: ClvUnavailableReason | None
    outcome: ClvOutcome
    # Both outcomes of the market, the first (YES) then the second (NO).
    outcomes: list[ClvOutcome]
    # Which way the entry traded the outcome. A sell is measured as the buy of the other outcome.
    side: Literal["buy", "sell"] | str
    # The price the caller got.
    entry: ClvEntry
    # The stored close of the outcome, as GET /api/v1/market/{condition_id}/close serves it.
    close: ClvClose
    # The CLV figures, set exactly when status is measured; every field null otherwise. Gross of fees.
    clv: ClvClv
    # The CLV definition, clv@v1, the large trades' own.
    basis_version: str


ClvUnavailableReason = Union[Literal["no_observation_in_lookback", "provider_empty_window", "provider_invalid_contract", "capture_window_closed", "no_game_start_time", "not_one_sided_resolution", "not_captured", "close_token_mismatch", "anchor_stale", "outcome_unknown"], str]


class ClvOutcome(TypedDict):
    """One outcome of the market."""
    # Provider outcome index: 0 is the YES leg, 1 the NO leg.
    index: int
    # The outcome's label.
    label: str | None


class ClvEntry(TypedDict):
    """The price the caller got."""
    # For a buy, the break-even probability of the bet, 0 to 1: the Polymarket price paid, or 1 divided by the
    # decimal odds. For a sell, the price received.
    price: float
    # The odds as sent, when the entry was sportsbook odds; null for a price entry.
    from_odds: str | None
    # The format from_odds was read in; null for a price entry.
    format: Literal["american", "decimal"] | str | None
    # The bought side's decimal odds: the total return per 1 staked.
    decimal_odds: float
    # When the bet was placed, as sent; null when not sent, which is read as a bet placed before kickoff. Format:
    # date-time.
    placed_at: str | None


class ClvClose(TypedDict):
    """The stored close of the outcome, as GET /api/v1/market/{condition_id}/close serves it."""
    # The close endpoint's status for the market.
    status: Literal["measured", "pending", "unavailable"] | str
    # Set exactly when close.status is unavailable.
    unavailable_reason: ClvUnavailableReason | None
    # The outcome's closing price, 0 to 1, whenever a close is stored: the stored YES price, or 1 minus it for the
    # NO leg. null otherwise, never 0.
    price: float | None
    # The market's kickoff as stored now. Format: date-time.
    game_start_time: str | None
    # The instant the close was measured at: the kickoff when it was captured. Format: date-time.
    close_anchor_at: str | None
    # true when kickoff has moved more than the 6-hour lookback since the close was captured. null without a
    # stored close.
    anchor_stale: bool | None
    # Start of the provider bucket the close is. Format: date-time.
    observed_at: str | None
    # Provider endpoint and grain, e.g. polymarket_data_v2_prices_history@minute-window-v1.
    source: str | None


class ClvClv(TypedDict):
    """The CLV figures, set exactly when status is measured; every field null otherwise. Gross of fees."""
    # Price entries only: the close minus the price paid (a sell: the price received minus the close), in cents
    # per share. null for an odds entry.
    cents: float | None
    # The close probability minus the entry's break-even probability, in percentage points. Positive beat the
    # close.
    points: float | None
    # The entry's decimal odds over the close's decimal odds, minus 1, in percent.
    price_pct: float | None
    # The entry's decimal odds times the close probability, minus 1, in percent: the expected return per unit
    # staked if the close was fair. Equal to price_pct against a Polymarket close.
    ev_at_close_pct: float | None


class ListMarketTradesResponse(TypedDict):
    object: Literal["list"]
    # Newest first by traded_at, then transaction_hash, then log_index.
    data: list[MarketTrade]
    # True when older fills in the window remain: send next_cursor for them.
    has_more: bool
    # Opaque mtr_v1_ cursor for the next page; null when has_more is false.
    next_cursor: str | None
    # The market's raw condition_id, lowercase.
    condition_id: str
    # What the record holds. A window outside it reads empty because it is outside the record, not because nothing
    # traded.
    coverage: ListMarketTradesResponseCoverage
    meta: ResponseMeta
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str


class MarketTrade(TypedDict):
    """One taker fill of 100 USD or more on a market, from the exchange's on-chain fill events."""
    # {transaction_hash}:{log_index}: one fill event, listed once. Deduplicate on it across reads.
    id: str
    # The fill's block time, to the second. Format: date-time.
    traded_at: str
    # The taker's side: BUY took outcome shares, SELL gave them.
    side: Literal["BUY", "SELL"] | str
    # The traded outcome's label; null when the market names none.
    outcome: str | None
    # 0 for the first (Yes) outcome token, 1 for the second (No).
    outcome_index: int
    # The traded outcome token's id (decimal string); null when the market holds none for that outcome.
    token_id: str | None
    # Fill price per share, 0 to 1.
    price: float
    # Outcome shares filled.
    shares: float
    # USDC notional of the fill.
    size_usd: float
    # The taker's wallet, lowercase.
    taker: str
    # The fill's transaction, lowercase 0x hex.
    transaction_hash: str
    # The fill event's log index in its transaction.
    log_index: int


class ListMarketTradesResponseCoverage(TypedDict):
    """What the record holds. A window outside it reads empty because it is outside the record, not because
    nothing traded."""
    # A fill smaller than this, in USD, is not stored: 100.
    min_size_usd: int
    # Where the record starts: the later of when recording began and 00:00 UTC on the day retention_days before
    # today. No fill before this instant is served. Format: date-time.
    recorded_from: str
    # Every fill at or before this instant is in the record, and a first page serves none after it. It trails now
    # by a few minutes. Format: date-time.
    complete_through: str
    # A stored fill is served at least this many days, then deleted.
    retention_days: int


class _ListMarketPriceMovesResponseRequired(TypedDict):
    object: Literal["list"]
    # Newest episode first by episode_started_at, then move_id. Can hold fewer than limit moves, even none, while
    # has_more is true.
    data: list[StoredPriceMove]
    # True when older moves may remain: send next_cursor for them. A page reads a fixed share of the history, so
    # follow next_cursor until has_more is false rather than stopping at a short page.
    has_more: bool
    meta: ResponseMeta


class ListMarketPriceMovesResponse(_ListMarketPriceMovesResponseRequired, total=False):
    # Opaque pm_v1_ cursor for the next page; absent when has_more is false.
    next_cursor: str
    total: int


class MarketPriceMovedData(TypedDict):
    """`market_price_moved` data, also the MarketPriceMoved frame on GET /api/v1/stream: a sports or
    esports market's outcome-0 midpoint moved a whole-cent level over one window. Prices are decimal
    strings at full precision. A missing value is null with its *_unavailable_reason."""
    best_ask: str
    best_bid: str
    concurrent_sharp_flow: MarketPriceMovedDataConcurrentSharpFlow1 | None
    concurrent_sharp_flow_unavailable_reason: Literal["read_failed"] | None
    condition_id: str
    # Format: date-time.
    detected_at: str
    direction: Literal["up", "down"] | str
    event_slug: str | None
    from_price: str
    game_state: MarketPriceMovedDataGameState1 | None
    game_state_unavailable_reason: Literal["no_event_slug", "no_game_state", "read_failed"] | str | None
    gap_before: bool
    label: str | None
    league: str | None
    level_cents: int
    market_slug: str | None
    move_cents: str
    # Format: date-time.
    observed_at: str | None
    outcome_index: int
    # Where the game stood at detected_at. in_play: its live state reports it live. pre_game: its live state is
    # neither live nor ended, or it has no live state yet and the market's scheduled start (the games endpoints'
    # ...
    phase: Literal["pre_game", "in_play", "unknown"] | str
    previous_level_cents: int
    source: str
    spread_cents: str
    to_price: str
    window_seconds: int
    # Format: date-time.
    window_start: str
    # Why book_depth_within_2c is null, and null when it is present. no_book: no full order book has arrived for
    # the market since tracking began, only quotes. book_changed: the best bid or ask moved after the latest full
    # ...
    book_depth_unavailable_reason: Literal["no_book", "book_changed", "band_not_covered"] | str | None
    # USD resting within 2 cents of outcome 0's midpoint on each side at detected_at, or null with
    # book_depth_unavailable_reason.
    book_depth_within_2c: MarketPriceMovedDataBookDepthWithin2c1 | None


class MarketPriceMovedDataConcurrentSharpFlow1(TypedDict):
    detected: bool
    grade_floor: Literal["S", "A", "B", "C", "D", "F"] | str
    net_flow_usd: float
    ranked_large_trades: int
    # Large trades on the market in the same window at any grade, ungraded wallets included. ranked_large_trades
    # is the part of them at grade_floor or better.
    large_trades_in_window: int | None


class MarketPriceMovedDataGameState1(TypedDict):
    clock: str | None
    ended: bool
    live: bool | None
    period: str | None
    scores: list[LiveSportsScoreEntry]
    status: str | None
    # Format: date-time.
    updated_at: str


class _LiveSportsScoreEntryRequired(TypedDict):
    # Team name, ordered for the league (away first where the league reads that way).
    team: str
    # This side's score as the provider sends it.
    score: str


class LiveSportsScoreEntry(_LiveSportsScoreEntryRequired, total=False):
    """One side's score line inside a `live_sports_updated` pulse."""
    # Esports series only: this side's current-map score. Absent on other sports.
    map_score: str


class MarketPriceMovedDataBookDepthWithin2c1(TypedDict):
    # USD resting on asks priced at or below the midpoint plus 0.02 (price times size), as a decimal string.
    ask_usd: str
    # USD resting on bids priced at or above the midpoint minus 0.02 (price times size), as a decimal string.
    bid_usd: str
    # When we received the full order book the sums come from. Its best bid and ask are the event's best_bid and
    # best_ask; deeper levels may have changed since. Format: date-time.
    book_observed_at: str


class StoredPriceMove(MarketPriceMovedData):
    """One stored price move: the market_price_moved payload of the episode's largest step, unchanged, plus
    move_id, episode_started_at and outcome_after."""
    # Stable id of the stored move: mv_ and a number.
    move_id: str
    # When the episode opened, the order of every page. detected_at is the step this item holds, the episode's
    # largest so far. Format: date-time.
    episode_started_at: str
    outcome_after: PriceMoveOutcomeAfter


class PriceMoveOutcomeAfter(TypedDict):
    """What outcome 0's midpoint did after the move, read from the live order book: two-sided with a spread
    of 10 cents or less. Each checkpoint is measured (mid and its read time), unavailable
    (unavailable_reason), or pending. Null never means 0."""
    # pending: a checkpoint is not due yet, or due and not read yet. final: every checkpoint is measured or
    # unavailable, and nothing here changes again.
    status: Literal["pending", "final"] | str
    # Outcome 0's midpoint at the first read at or after detected_at + 15 minutes, as a decimal string; null until
    # measured or when unavailable.
    mid_15m: str | None
    # When the 15-minute midpoint was read. Format: date-time.
    mid_15m_at: str | None
    # Whether the 15-minute midpoint kept at least half of the move; null when not measured.
    held_15m: bool | None
    # no_quote: no two-sided quote with a spread of 10 cents or less at the checkpoint (an empty or one-sided
    # book, a settled market). missed: no read landed within 5 minutes of the checkpoint.
    mid_15m_unavailable_reason: Literal["no_quote", "missed", None] | str | None
    # As mid_15m, at detected_at + 60 minutes.
    mid_60m: str | None
    # When the 60-minute midpoint was read. Format: date-time.
    mid_60m_at: str | None
    # Whether the 60-minute midpoint kept at least half of the move; null when not measured.
    held_60m: bool | None
    # As mid_15m_unavailable_reason.
    mid_60m_unavailable_reason: Literal["no_quote", "missed", None] | str | None
    # As mid_15m, at the market's scheduled kickoff, for a pre-game move only.
    mid_kickoff: str | None
    # When the kickoff midpoint was read. Format: date-time.
    mid_kickoff_at: str | None
    # Whether the kickoff midpoint kept at least half of the move; null when not measured and for every move that
    # was not pre-game.
    held_kickoff: bool | None
    # no_quote and missed as for mid_15m_unavailable_reason. not_pre_game: the move was in play or its phase
    # unknown, so it has no kickoff checkpoint. no_scheduled_start: the market had no scheduled start recorded.
    # ...
    mid_kickoff_unavailable_reason: Literal["no_quote", "missed", "not_pre_game", "no_scheduled_start", "past_scheduled_start", None] | str | None


class GetMarketWalletsInOutResponse(TypedDict):
    object: Literal["market_wallets_in_out"]
    data: MarketWalletsInOut
    meta: ResponseMeta


class MarketWalletsInOut(TypedDict):
    """One market's net buyers and net sellers over a 24h or 7d window, as the market page's wallets in/out
    panel shows a Pro viewer."""
    # The market's raw provider condition id.
    condition_id: str
    # The window the nets are summed over: 24h or 7d.
    window: str
    # The window's inclusive start; null only when the bounds are unknown. Format: date-time.
    window_start: str | None
    # The window's inclusive end, the read's clock; null only when the bounds are unknown. Format: date-time.
    window_end: str | None
    # Totals over every wallet that traded the market in the window, not only the listed 50.
    summary: MarketWalletsInOutSummary
    # Wallets whose net is positive, largest first, at most 25.
    net_buyers: list[MarketWalletNet]
    # Wallets whose net is negative, most negative first, at most 25.
    net_sellers: list[MarketWalletNet]


class MarketWalletsInOutSummary(TypedDict):
    """Totals over every wallet that traded the market in the window, not only the listed 50."""
    # Wallets with a positive net in the window.
    wallets_in: int
    # Wallets with a negative net in the window.
    wallets_out: int
    # The sum of every wallet's net, in USD. A fully rotated wallet nets zero and is on neither side.
    net_usd: float


class MarketWalletNet(TypedDict):
    """One wallet's net in the window."""
    # Lowercase proxy wallet.
    address: str
    # The name the site shows: the 0xinsider username, else the shortened address.
    display_name: str
    # Today's grade; null for an ungraded or untracked wallet.
    grade: Literal["S", "A", "B", "C", "D", "F"] | str | None
    # Buys minus sells in the window, both outcomes, in USD: the matched notional, fees excluded.
    net_usd: float
    # Fills in the window.
    trades: int
    # The wallet's newest trade on any market, at or before window_end; null when unknown. Format: date-time.
    last_traded_at: str | None
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class _ListSuspiciousTradesResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[SuspiciousTrade]
    has_more: bool
    meta: ResponseMeta


class ListSuspiciousTradesResponse(_ListSuspiciousTradesResponseRequired, total=False):
    next_cursor: str
    # Total matching rows when the read model exposes a count; the key is absent when it does not.
    total: int


class SuspiciousTrade(TypedDict):
    # Prefixed ID (rf_...).
    id: str
    # Stored score that met the live flag threshold.
    suspicion_score: float
    # The live scorer persists one threshold class.
    severity: Literal["flag"]
    trader: SuspiciousTradeTrader
    market: SuspiciousTradeMarket
    scores: SuspiciousTradeScores
    # Stored whale_alerts.suspicion_signals JSON from the scorer.
    evidence: Any
    # Stored trade timestamp. Format: date-time.
    created_at: str
    # Closing line value against the market's stored close (GET /api/v1/market/{condition_id}/close), the same
    # object large trades carry. Always present; status says whether it is measured.
    clv: SuspiciousTradeClv
    # How the market settled for the trade's side. A flag is a lead, not a verdict; this is what followed it.
    result: SuspiciousTradeResult
    # What else the wallet holds that pays if the flagged outcome loses: the hedge the Suspicious trades page
    # shows. Only outcomes that cannot win together with the flagged one count: the other outcome of the same
    # market, and ...
    hedge: SuspiciousTradeHedge1 | None
    # The traded outcome's label (for example "Yes", "No" or a team name), from the trade's trusted outcome index
    # against the market. Null when the index is not trusted or the market has no label for it.
    outcome: str | None
    # Fill price of the traded outcome, from 0 to 1.
    price: float
    # Trade direction: BUY or SELL, or UNKNOWN when the stored side is neither.
    side: str
    # USD notional of the fill. Null when the trade stored none.
    size_usd: float | None
    # When the trade filled. The same instant as created_at; a flag scored after the fill still carries the fill
    # time. Format: date-time.
    traded_at: str


class SuspiciousTradeTrader(TypedDict):
    id: str
    address: str
    username: str | None
    # The wallet's first trade 0xinsider recorded, the same trader.first_trade_at a large trade carries. Equal to
    # traded_at when the flagged fill was the wallet's first trade. Null until the wallet has one. Format: date-
    # time.
    first_trade_at: str | None
    # Distinct other markets the wallet had traded before this fill, counted when the trade was scored. It does
    # not change when the wallet trades again. Null unless prior_markets_status is counted.
    prior_markets: int | None
    # Why prior_markets holds a count or is null. counted: the exact count. not_counted: the wallet had traded
    # more markets before the fill than the flag records a count for. unknown: the wallet's earlier trading was
    # not ...
    prior_markets_status: Literal["counted", "not_counted", "unknown", "not_recorded"] | str
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class _SuspiciousTradeMarketRequired(TypedDict):
    id: str
    condition_id: str
    # Canonical market question when available.
    title: str | None


class SuspiciousTradeMarket(_SuspiciousTradeMarketRequired, total=False):
    # The market's slug, the field a large trade carries. Omitted when the market has none.
    slug: str


class SuspiciousTradeScores(TypedDict):
    # Deprecated: always null, because the live scorer records no timing component. How long before kickoff the
    # trade filled is clv.close_anchor_at minus created_at.
    timing: float | None
    # Deprecated: always null, because the live scorer records no edge component. The trade's edge over the
    # closing line is clv.clv_cents.
    edge: float | None
    # Numeric evidence.size when recorded; otherwise null.
    size: float | None
    # Numeric evidence.fresh when recorded; otherwise null.
    fresh_wallet: float | None


class SuspiciousTradeClv(TypedDict):
    """Closing line value against the market's stored close (GET /api/v1/market/{condition_id}/close), the
    same object large trades carry. Always present; status says whether it is measured."""
    # The CLV definition, clv@v1.
    basis_version: str
    # The anchor pre_kickoff was judged against: the stored close's anchor, else the market's kickoff. Format:
    # date-time.
    close_anchor_at: str | None
    # The traded outcome's closing price, 0 to 1, whenever a usable close is stored and the outcome is known, in
    # play included.
    close_price: float | None
    # Cents per share, positive when the trade beat the close: buy is (close_price - price) * 100, sell is (price
    # - close_price) * 100. Gross of fees. Computed from the trade's exact stored price; price on the wire is
    # rounded ...
    clv_cents: float | None
    # Whether the trade filled before close_anchor_at. null when the market has no anchor.
    pre_kickoff: bool | None
    # measured: clv_cents is set. in_play: traded at or after the close anchor (kickoff), no CLV is defined.
    # pending: traded before kickoff and the market's close is not stored yet. unavailable: see
    # unavailable_reason.
    status: Literal["measured", "in_play", "pending", "unavailable"] | str
    # Set exactly when status is unavailable. The market's reasons (see MarketClose.unavailable_reason), plus
    # anchor_stale (the kickoff moved after the close was captured) and outcome_unknown (the traded outcome is not
    # known ...
    unavailable_reason: Literal["no_observation_in_lookback", "provider_empty_window", "provider_invalid_contract", "capture_window_closed", "no_game_start_time", "not_one_sided_resolution", "not_captured", "close_token_mismatch", "anchor_stale", "outcome_unknown"] | str | None
    # clv_cents - taker_fee_cents: the CLV after the fee the fill paid, cents per share. Set exactly when both are
    # set.
    clv_after_fees_cents: float | None
    # The fee the fill paid as taker, cents per share, from the exchange's on-chain record of the fill (the
    # OrderFilled event in its Polygon receipt); the trader is its taker. Polymarket charges only takers, so a
    # buy's fee ...
    taker_fee_cents: float | None


class SuspiciousTradeResult(TypedDict):
    """How the market settled for the trade's side. A flag is a lead, not a verdict; this is what followed
    it."""
    # won: the trade's side won at settlement, a buy whose outcome won or a sell whose outcome lost. lost: the
    # opposite. void: the market resolved to neither side (cancelled or 50-50). pending: the market has not
    # resolved to ...
    status: Literal["won", "lost", "void", "pending", "unknown"] | str
    # When the market resolved. Set when status is won, lost or void. Format: date-time.
    resolved_at: str | None
    # What the fill made or lost at settlement, in USDC: shares times (payout - price) for a buy, shares times
    # (price - payout) for a sell, the payout 1 for the winning outcome and 0 for a losing one. Gross of fees and
    # of ...
    pnl_usdc: float | None


class SuspiciousTradeHedge1(TypedDict):
    """A fact about positions, never a verdict."""
    # Which positions were measured. `live`: the wallet's current positions, while they can still show the hedge.
    # `at_flag`: the positions frozen when the trade was flagged, served once the current ones cannot (the market
    # ...
    basis: Literal["live", "at_flag"] | str
    # Each opposing position, largest cost first. Empty unless `state` is `hedged`.
    legs: list[SuspiciousTradeHedge1LegsItem]
    # The legs' total cost in USD: `0` for `none`, null when a leg's entry price is unknown or nothing was
    # measured.
    opposing_usd: float | None
    # When Polymarket listed the positions measured. For `unknown` with `stale`, the last listing, too old to
    # measure from (null on a flag recorded before that time was kept). Null for every other state. Format: date-
    # time.
    positions_at: str | None
    # `hedged`: holds at least one leg. `none`: holds no leg. `unknown`: see `unknown_reason`, and never read it
    # as `none`. `sell`: the flagged trade is a sell, which takes no side, so nothing is measured.
    state: Literal["hedged", "none", "unknown", "sell"] | str
    # Set exactly when `state` is `unknown`. `not_loaded`: no position listing for the wallet. `stale`: the last
    # listing is older than the freshness bound. `market_decided`: the flagged market resolved or closed. ...
    unknown_reason: Literal["not_loaded", "stale", "market_decided", "read_failed", "not_recorded"] | str | None


class SuspiciousTradeHedge1LegsItem(TypedDict):
    # The leg's market.
    condition_id: str
    # The leg's outcome index in that market, 0 or 1 in Polymarket's outcome order (0 is Yes on a Yes/No market).
    outcome_index: int
    # Where the money is, in the market's words: the outcome's name ("Raptors"), the market for a generic Yes
    # ("Draw (Real Madrid CF vs. Sevilla FC)"), or "No on" the market for a generic No.
    place: str
    # True for the other outcome of the flagged market itself.
    same_market: bool
    # Shares held. Null only when the amount has no finite number.
    shares: float | None
    # Shares times the wallet's average entry price, in USD. Null when Polymarket gave no entry price.
    usd: float | None


class GetSuspiciousTradeResponse(TypedDict):
    object: Literal["suspicious_trade"]
    data: SuspiciousTrade
    meta: ResponseMeta


class _ListFuturesResponseRequired(TypedDict):
    data: list[ListFuturesResponseDataItem]
    has_more: bool
    meta: ResponseMeta
    object: str


class ListFuturesResponse(_ListFuturesResponseRequired, total=False):
    next_cursor: str
    total: int


class _ListFuturesResponseDataItemRequired(TypedDict):
    category: str | None
    # Format: date-time.
    end_date: str | None
    event_slug: str
    market_count: int
    object: str
    sport: str | None
    url: str


class ListFuturesResponseDataItem(_ListFuturesResponseDataItemRequired, total=False):
    volume: ListFuturesResponseDataItemVolume


class ListFuturesResponseDataItemVolume(TypedDict):
    unit: str
    value: float


class _ListGamesResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[Game]
    has_more: bool
    # When this read assembled the catalog; with status ended, cancelled or postponed, when it read the stored
    # records. Per-source vintage is on each game's freshness. Format: date-time.
    as_of: str
    coverage: GamesCoverage
    meta: ResponseMeta


class ListGamesResponse(_ListGamesResponseRequired, total=False):
    # Pass as cursor for the next page. Present only when has_more is true.
    next_cursor: str


class _GameRequired(TypedDict):
    object: Literal["game"]
    # The game's identity, for example mlb-mil-cin-2026-06-22. The same key the live_sports_updated webhook pulse
    # carries and the same key /api/v1/games/{event_slug} takes.
    event_slug: str
    status: GameStatus
    # Both sides, in the provider's own order. That order states no home or away: Polymarket lists the away team
    # first in US leagues and the home team first in soccer. Read a market's side for home and away. Empty when
    # the ...
    competitors: list[GameCompetitor]
    # Whether this read includes a market classified as paying on a draw, including the independent draw leg of a
    # soccer 1X2 event or of a cricket match that can end in a draw. Read this instead of assuming a two-outcome
    # ...
    draw_offered: bool
    # The game's winner markets the sports board binds to its sides (the moneyline, or the three legs of a game
    # that can end in a draw: a soccer 1X2 event, or a Test or first-class cricket match), ordered by
    # condition_id. ...
    markets: list[GameMarket]
    freshness: GameFreshness
    coverage: GameCoverage
    # The game's page on 0xinsider.
    url: str


class Game(_GameRequired, total=False):
    """One sports or esports game: both sides, its schedule, provider status, its winner markets (the
    moneyline, or the soccer 1X2 legs) with their available provider moneyline price states and
    liquidity, and the game's traded volume. The event's other markets are on GET
    /api/v1/games/{event_slug}/markets. Assembled from the same provider-first live and upcoming
    projections the site's boards use, with no request-time provider fan-out."""
    # The provider's Gamma gameId, as a string. Omitted when the canonical owner has no single value for this
    # slug: the provider stamps one gameId across an event's derivative siblings, so an ambiguous read is reported
    # as ...
    game_id: str
    # The canonical sport bucket, for example Soccer or Table Tennis. Omitted when neither the board scope nor the
    # provider category names one.
    sport: str
    # The league tag, for example nfl or epl. Omitted for a sport served as one whole bucket with no league scope.
    league: str
    # The provider's event title, served while the board carries the game. Omitted when the provider sent none,
    # and on a game served from its stored record (freshness.source stored), which keeps no event title;
    # competitors ...
    title: str
    # Kickoff in UTC, as the provider supplied it. Omitted when the provider published none; coverage.schedule
    # then reads unavailable. Format: date-time.
    scheduled_at: str
    # The esports series length, for example Bo3. Omitted for everything else.
    series_format: str
    sharp_money: GameSharpMoney
    # The game's traded volume, with its source, basis, unit and observation clock. A client can rank or filter
    # games by volume.value. A live or upcoming game carries the figure the sports board holds for it. A game read
    # from ...
    volume: GameVolume
    # A tennis game's tournament edition: its tier, city and country, venue time zone and official dates, from
    # 0xinsider's reviewed registry, the same facts the game's page states. Omitted outside tennis, on a game read
    # from ...
    tournament: GameTournament
    # An esports series' maps, each with its score per competitor and its result, the map in play, and when the
    # reading behind them was taken. The same per-map state the game's page shows. Present on every esports game,
    # ...
    map_state: GameMapState


class _GameStatusRequired(TypedDict):
    # scheduled: kickoff is ahead, or the provider still lists the game open and neither in play nor ended. With
    # no live-score frame a game stays scheduled past its kickoff until the provider says otherwise. live: the ...
    state: Literal["scheduled", "live", "paused", "ended", "postponed", "cancelled", "suspended", "delayed", "unknown"] | str
    # Whether the game is over. Always present. It turns back to false in one case: an ATP, WTA or Davis Cup
    # singles match that the Polymarket Sports WebSocket reported over, then sent in play with a score past the
    # one it ...
    ended: bool
    # When the game ended (RFC 3339 UTC), as observed. Always present. It is null unless state is ended and an end
    # was observed. It is never inferred from the kickoff, the clock or the market's resolution. Null on an ended
    # ...
    ended_at: str | None
    # Who observed ended_at. Always present, and null exactly when ended_at is null. sports_ws: the first
    # Polymarket Sports WebSocket frame that reported the game final, at the time it was received; for a tennis
    # match the ...
    ended_at_source: Literal["sports_ws", "gamma_finished", "api_tennis"] | str | None


class GameStatus(_GameStatusRequired, total=False):
    """Where the game is in its own life, as the provider reports it. A postponement, a cancellation and a
    suspension each keep their own state, so a client can tell a game that will be played later from one
    that never will be."""
    # The provider status folded onto one vocabulary across leagues. unknown means the provider sent a value this
    # API has no meaning for; provider_status keeps that value verbatim. Omitted when no live-score frame carries
    # a ...
    match_status: Literal["scheduled", "in_progress", "halftime", "penalty_shootout", "delayed", "suspended", "final", "final_overtime", "final_shootout", "awarded", "forfeit", "not_necessary", "postponed", "cancelled", "unknown"] | str
    # The live-score feed's status string, verbatim. Omitted when no live-score frame carries one. This API never
    # puts a label of its own here, such as Scheduled for a listed game. Omitted with match_status on an ended
    # game ...
    provider_status: str
    # The period as readers read it, for example Q3, End Q2 or T5: the provider's period label, except in women's
    # college basketball (league cwbb), whose feed names its four quarters with the men's halves vocabulary; there
    # ...
    period: str
    # The game clock as the provider spells it, never reformatted. Omitted when the provider sent none.
    clock: str
    # Whether the game is in play. It is the provider's own in-play flag, except that three cases read false: a
    # game the provider reports suspended (period SUS), a game rescheduled to a later kickoff, and a game that the
    # ...
    live: bool
    # The live-score feed's period string, verbatim. Omitted when the provider sent none.
    provider_period: str


class _GameCompetitorRequired(TypedDict):
    # The team as its moneyline outcome names it, the same before, during and after the game (Jaguars, Penn).
    # Where no outcome names the team, for example a soccer game's Yes/No win markets, the provider's full name
    # (FC ...
    name: str


class GameCompetitor(_GameCompetitorRequired, total=False):
    """One side of the game."""
    # The name the team goes by on screen, for example Kansas City Chiefs where name is Chiefs, or Texas Tech Red
    # Raiders. The same name a Pick of the Day's sports_context gives the team. Omitted when 0xinsider holds no
    # team ...
    full_name: str
    # The team's short code in upper case, for example KC. Omitted when 0xinsider holds no team record for this
    # side, or the record has no code.
    short_label: str
    # The provider's league-scoped competitor id, as a string. Omitted when the provider has not identified this
    # side; coverage.competitors then reads labels.
    provider_id: str
    # Absolute HTTPS URL for the team crest or logo. Omitted when there is none. 0xinsider-hosted crests are
    # served from https://api.0xinsider.com/api/sports/team-logos/... and provider URLs are percent-encoded.
    logo: str
    # true when the logo's artwork disappears on a dark background, so draw it on a light plate. Omitted means
    # false.
    logo_mark_dark: bool
    # true when the logo's artwork disappears on a white background, so draw it on a dark plate. Omitted means
    # false.
    logo_mark_light: bool
    # true when logo_mark_dark and logo_mark_light are both measurements of this exact logo. Omitted means the
    # logo has not been measured yet, so the two flags say nothing about it.
    logo_mark_measured: bool
    # The provider's score for this side, verbatim. A string because the provider sends one: a set score, a map
    # score and a run total are not all integers. On ITF singles the provider can be API-Tennis, written as
    # Polymarket ...
    score: str
    # The provider's season record for this side, for example 12-4. Omitted when the provider sent none.
    record: str


class _GameMarketRequired(TypedDict):
    # The mkt_-prefixed market id every other V1 response uses.
    id: str
    # The raw provider condition id.
    condition_id: str
    # The Polymarket protocol the market trades on: v1 (CTF) or v2 (Protocol V2), read from the condition id, as
    # GET /api/v1/games/{event_slug}/markets serves it. On a v2 market each outcome_token_ids entry is a V2
    # position ...
    protocol_version: Literal["v1", "v2"] | str
    # Always polymarket.
    platform: Literal["polymarket"]


class GameMarket(_GameMarketRequired, total=False):
    """One Polymarket market linked to this game."""
    # The game's Protocol V2 copy event (polyv2...) this market belongs to, on a market GET
    # /api/v1/games?protocol_version=v2 lists from that copy, which it does only while Polymarket's Gamma API
    # still serves the copy; GET ...
    copy_event_slug: str
    # The provider's market slug. Omitted when the provider sent none.
    slug: str
    # The provider's own market type, for example moneyline or spread. Omitted when the provider sent none. Not an
    # enum: the provider owns this vocabulary and adds to it.
    sports_market_type: str
    # Which side of the game this market's YES leg pays. home and away are the provider's own home/away
    # designation of the team the YES leg names (Polymarket's teams[].ordering), never its place in competitors.
    # The legs of a ...
    side: Literal["home", "away", "draw", "other"] | str
    # What the market's YES outcome is. On a two-outcome market it is Polymarket's own text for its first outcome,
    # usually a team or player, and outcome_no names the other. A three-way game, a soccer 1X2 event or a cricket
    # ...
    outcome_yes: str
    # What the market's NO outcome is. On a two-outcome market it is Polymarket's own text for its second outcome,
    # usually the other team or player. Omitted on a leg of a three-way game, whose NO outcome is every result but
    # ...
    outcome_no: str
    # Polymarket CLOB token ids in the provider's own outcome-index order. Omitted when the provider has published
    # none for this market.
    outcome_token_ids: list[str]
    # Default provider moneyline state. Omitted when this market has no classified moneyline projection;
    # incomplete and invalid projections remain explicit.
    prices: GameMarketPrices
    # Polymarket's reported liquidity for this market. Omitted when the provider read carried none, and on a
    # finished game read from its stored record; never 0 in place of a missing figure.
    liquidity: GameMarketLiquidity
    # How Polymarket's oracle settled or is settling this market, the block GET /api/v1/games/{event_slug}/markets
    # serves, from the same per-game store. Always present on GET /api/v1/games/{event_slug}; on GET /api/v1/games
    # ...
    settlement: GameMarketSettlement
    # Polymarket's top of book for this market's YES outcome (outcome_yes), on traded and untraded markets alike;
    # on a market nobody has traded, where prices reads incomplete, it is the only price the game carries. Omitted
    # ...
    yes_quote: GameMarketQuote


class GameMarketPrices(TypedDict):
    """Provider-owned moneyline state with the observation clock that can be compared with game freshness."""
    provider: GameMarketProviderPrices
    # Board cache vintage for Gamma or the older CLOB leg clock. Null when no reliable clock is available; never a
    # Gamma-authored timestamp. Format: date-time.
    observed_at: str | None
    # The clock used for observed_at. board_snapshot is this service’s cache observation, not a provider source
    # timestamp.
    observation_source: Literal["board_snapshot", "clob_display"] | str


class GameMarketPricePaired(TypedDict):
    """A validated provider moneyline pair bound to the two competitors."""
    state: Literal["paired"]
    competitor_a: GameMarketPriceCompetitor
    competitor_b: GameMarketPriceCompetitor
    # Whether competitor A is the provider YES leg.
    competitor_a_is_yes: bool
    binding_provenance: GameMarketPriceBindingProvenance


class _GameMarketPriceCompetitorRequired(TypedDict):
    # The provider competitor label.
    label: str
    # Unrounded provider price in [0, 1].
    price: float
    # Which provider price observation supplies this leg.
    price_provenance: Literal["gamma_outcome_prices", "clob_display"] | str


class GameMarketPriceCompetitor(_GameMarketPriceCompetitorRequired, total=False):
    """One competitor-bound provider moneyline price. No YES/NO inference is required."""
    # The provider competitor id when identity is available. Format: int64.
    provider_id: int


# How the existing sports-board writer bound prices to competitors.
GameMarketPriceBindingProvenance = Union[Literal["provider_ids", "exact_labels", "containment_labels", "elimination"], str]


class _GameMarketPriceIncompleteRequired(TypedDict):
    state: Literal["incomplete"]
    reason: Literal["outcome_prices_missing", "outcome_price_leg_missing", "zero_price_sentinel", "display_price_pair_unavailable", "outcome_identity_unavailable", "final_score_unavailable"] | str


class GameMarketPriceIncomplete(_GameMarketPriceIncompleteRequired, total=False):
    """The provider moneyline pair is incomplete; no numeric pair is invented."""
    # Whether competitor A is the provider YES leg.
    competitor_a_is_yes: bool
    # The provider competitor id when identity is available. Format: int64.
    competitor_a_provider_id: int
    # The provider competitor id when identity is available. Format: int64.
    competitor_b_provider_id: int
    binding_provenance: GameMarketPriceBindingProvenance


class _GameMarketPriceInvalidRequired(TypedDict):
    state: Literal["invalid"]
    reason: Literal["team_cardinality", "outcome_cardinality", "price_cardinality", "non_finite_price", "out_of_range_price", "non_complementary_prices", "ambiguous_identity", "final_identity_mismatch"] | str


class GameMarketPriceInvalid(_GameMarketPriceInvalidRequired, total=False):
    """The provider moneyline pair is invalid; no numeric pair is invented."""
    # Whether competitor A is the provider YES leg.
    competitor_a_is_yes: bool
    # The provider competitor id when identity is available. Format: int64.
    competitor_a_provider_id: int
    # The provider competitor id when identity is available. Format: int64.
    competitor_b_provider_id: int
    binding_provenance: GameMarketPriceBindingProvenance


GameMarketProviderPrices = Union[GameMarketPricePaired, GameMarketPriceIncomplete, GameMarketPriceInvalid]


class _GameMarketLiquidityRequired(TypedDict):
    # The provider's figure at full precision.
    value: float
    # Always gamma: the Polymarket Gamma API.
    source: Literal["gamma"]


class GameMarketLiquidity(_GameMarketLiquidityRequired, total=False):
    """One market's liquidity as Polymarket reports it (Gamma liquidityNum), verbatim. Polymarket documents
    it only as reported market liquidity, with no unit. It describes the market's resting order book,
    not traded volume."""
    # When 0xinsider read the sports board body this figure came from, never a provider-authored timestamp.
    # Omitted when that read has no clock. Format: date-time.
    observed_at: str


class GameMarketSettlement(TypedDict):
    """How Polymarket's oracle settled or is settling this market, the block GET
    /api/v1/games/{event_slug}/markets serves, from the same per-game store. Always present on GET
    /api/v1/games/{event_slug}; on GET /api/v1/games only with expand=settlement. It never waits for
    Polymarket: a settled market reads its recorded settlement on the first read, and any other market
    of a game not read lately reads status unavailable while its read starts."""
    # Format: date-time.
    expected_settlement_time: str | None
    # Format: date-time.
    observed_at: str | None
    oracle_status: str | None
    payouts: list[int] | None
    proposed_answer: Literal["outcome_0", "outcome_1", "split", "too_early"] | str | None
    # Format: date-time.
    resolved_at: str | None
    result: Literal["outcome", "split", "partial"] | str | None
    settled: bool | None
    settlement_time_basis: str | None
    status: Literal["observed", "not_posed", "unavailable"] | str
    was_disputed: bool | None
    winning_outcome_index: int | None
    # Format: date-time.
    oracle_updated_at: str | None


class _GameMarketQuoteRequired(TypedDict):
    # The highest resting bid for the YES outcome, 0 to 1. null when Polymarket reports no bid.
    best_bid: float | None
    # The lowest resting ask for the YES outcome, 0 to 1. null when Polymarket reports no ask.
    best_ask: float | None
    # Always gamma: the Polymarket Gamma API.
    source: Literal["gamma"]


class GameMarketQuote(_GameMarketQuoteRequired, total=False):
    """The YES outcome's best bid and best ask as Polymarket reports them (Gamma bestBid and bestAsk),
    verbatim; no midpoint is computed from them. In a binary market the NO outcome's book mirrors this
    one (its bid is 1 minus this ask). Per-outcome CLOB books with depth are on GET
    /api/v1/games/{event_slug}/markets?expand=quotes."""
    # When 0xinsider read the sports board body this quote came from, never a provider-authored timestamp. Omitted
    # when that read has no clock. Format: date-time.
    observed_at: str


class _GameFreshnessRequired(TypedDict):
    # What produced this game: live or upcoming, the board half that carried it, or stored, its stored record. A
    # stored game is a started game that has left the board (GET /api/v1/games/{event_slug}, and GET /api/v1/games
    # ...
    source: Literal["live", "upcoming", "stored"] | str
    # Whether that half returned a truthful source body for this read.
    source_status: Literal["ok", "unavailable"] | str
    # Whether that half had a source body at all. not_applicable means the sport has no configured source for that
    # half.
    source_availability: Literal["available", "unavailable", "not_applicable"] | str
    # Freshness of the cached source body, never inferred from the response clock or the row count. not_applicable
    # for a stored game, whose record is final.
    source_freshness: Literal["fresh", "stale", "unknown", "not_applicable"] | str
    # Whether a reader should be told these rows are behind. This applies the half's own servable-age bar (15 s
    # live, 120 s upcoming), which is not the same as source_freshness: a live board whose scores are seconds old
    # reads ...
    delayed: bool
    # Whether this game's score and clock are current, judged on how often this league's feed sends a frame, and
    # independent of source_freshness, which dates the board: a board can be seconds old while one game's frame is
    # ...
    scores_freshness: Literal["fresh", "stale", "unknown", "not_applicable"] | str


class GameFreshness(_GameFreshnessRequired, total=False):
    """How current this game's facts are. Independent per source: the board half that produced the game,
    and the live-score frame that produced its scores."""
    # The source body's data vintage. Omitted when the read has no vintage anchor, which is not age zero. For a
    # stored game, the later of its last live-score write and its last leg settlement. Format: date-time.
    source_observed_at: str
    # Age of source_observed_at in seconds, capped at 600. Omitted past the cap or with no anchor.
    source_age_seconds: int
    # When this game's score was last observed. For a score read from Polymarket's Gamma API it is at or before
    # the time Gamma generated that response, and never after 0xinsider requested it. Gamma's cache currently
    # serves a ...
    scores_observed_at: str
    # The provider's own frame clock. Omitted when the frame carries none. Format: date-time.
    scores_source_at: str
    # Seconds since this game's last Sports WebSocket frame. The esports feed resends an unchanged series about
    # every 20 seconds, so this dates the feed's last frame, not the last score change. Omitted when no Sports ...
    scores_age_seconds: int


class GameCoverage(TypedDict):
    """What this game's read actually supplied, so a client branches on coverage instead of on a missing
    key."""
    # available when a live-score frame supplied a score for this game. A game no live-score feed has reported
    # yet, as most scheduled games are, reads unavailable.
    scores: Literal["available", "unavailable"] | str
    # provider_ids when every side carries a provider id, labels when only the provider's names identify them,
    # unavailable when neither exists. Do not join on names when this reads labels.
    competitors: Literal["provider_ids", "labels", "unavailable"] | str
    # available when the provider supplied a kickoff.
    schedule: Literal["available", "unavailable"] | str


class GameSharpMoney(TypedDict):
    """Event-level sharp money for one game. Every aggregate field is null unless status is computed,
    except lifecycle and at_kickoff, which describe the game; null means unknown, never zero."""
    allocation: Literal["exact", "degraded"] | str | None
    # Format: date-time.
    computed_at: str | None
    event_slug: str
    holders_partial: bool | None
    # live: before the game started (before its scheduled start and before it was reported live), the only
    # lifecycle whose outcomes carry pct and a leader. in_play: past its scheduled start, or reported live, and
    # not over, a ...
    lifecycle: Literal["live", "settled", "indeterminate", "ended", "in_play"] | str | None
    # Format: date-time.
    money_as_of: str | None
    object: str
    outcomes: list[GameSharpMoneyOutcomesItem]
    status: Literal["computed", "not_computed", "unavailable"] | str
    total_usd: float | None
    trader_count: int | None
    unallocated_usd: float | None
    verdict: GameSharpMoneyVerdict | None
    # The split as the site last recorded it before the game started (before its scheduled start and before it was
    # reported live), valued at the prices of that moment, while lifecycle is in_play, ended or settled, so ...
    at_kickoff: GameSharpMoneyAtKickoff1 | None
    # Net in-play buys by S and A grade wallets on a game's moneyline since its start (#36857), by side, in
    # dollars, while lifecycle is in_play. Each wallet's in-play sells offset its in-play buys on the same outcome
    # (floored ...
    since_start: GameSharpMoneySinceStart1 | None
    # Why the verdict named no side (#36857, #36883, #37275, #37343). On no_clear_lean, divided: S and A wallets
    # disagree, either a side other than the money leader holds at least $500 from at least 2 more S and A wallets
    # ...
    no_lean_reason: Literal["aligned", "divided", "too_few_wallets"] | str | None


class GameSharpMoneyOutcomesItem(TypedDict):
    is_leader: bool
    label: str
    pct: int
    # The side the provider designates this outcome's team: home or away, by Polymarket's own home/away
    # designation (teams[].ordering), never the outcome's place in this list; draw for a 1X2 draw. null when the
    # provider ...
    side: Literal["home", "draw", "away", None] | str | None
    usd: float
    # Wallets holding this outcome, by grade: usd counts s and a; b, c, d and f hold it and their money is not
    # counted.
    wallets: GameSharpMoneyWallets
    # The most one S or A wallet holds of usd, on the same basis, never above usd (#36883). Published while
    # lifecycle is live and usd > 0; null when usd is 0, when lifecycle is in_play, ended, settled or
    # indeterminate, or ...
    top_wallet_usd: float | None
    # The S or A wallet behind top_wallet_usd: the one holding the largest part of usd, not the first holder by
    # grade (#37330). null whenever top_wallet_usd is null.
    top_wallet: GameSharpMoneyTopWallet | None
    # This outcome's price as a share of the game's outcomes, 0 to 1: its implied probability over the sum of
    # every outcome's, the price divergence is measured against (#37330). Published while lifecycle is live and
    # the money ...
    price_share: float | None
    # How far this outcome's share of the graded USD sits from price_share, as a fraction from -1 to 1 at full
    # precision; above 0 when the money is heavier than the price (#37330). The share is usd over the attributed
    # graded ...
    divergence: float | None
    # S and A shares that pay $1 each if this outcome wins, at full precision (#37330). A two-way game counts one
    # side of its market. A three-way game counts this outcome's Yes shares plus the No shares of every other ...
    shares: float | None
    # A three-way game's outcome, its own market's Yes and No money held apart (#37330, #37352). The outcome's usd
    # is its Yes money plus a price-weighted part of the other outcomes' No money; yes and no show its own
    # market's ...
    leg_yes_no: GameSharpMoneyOutcomesItemLegYesNo1 | None


class GameSharpMoneyWallets(TypedDict):
    """Wallet counts by grade. c, d and f are null together when the read did not count the lower grades
    (#37330): unknown, never zero."""
    s: int
    a: int
    b: int
    c: int | None
    d: int | None
    f: int | None


class GameSharpMoneyTopWallet(TypedDict):
    """The S or A wallet holding the largest part of a side's graded money (#37330)."""
    # The wallet's address.
    address: str
    # Its display name; null when it has none.
    name: str | None
    # Its grade: only S and A wallets' money is counted.
    grade: Literal["S", "A"] | str


class GameSharpMoneyOutcomesItemLegYesNo1(TypedDict):
    yes: GameSharpMoneyLegSide
    no: GameSharpMoneyLegSide


class GameSharpMoneyLegSide(TypedDict):
    """One token of a three-way outcome's own market, its Yes or its No (#37330)."""
    # S and A USD held in this token, at full precision. On a settled game, the realized profit of the S and A
    # wallets that held this token and redeemed it in profit, 0 on that market's losing token (#37352).
    usd: float
    # Integer share of the game's pool of the same token: this token's usd over the sum of every outcome's Yes
    # usd, or No usd; the three sum to 100. 0 on every outcome unless lifecycle is live, and when the pool holds
    # no ...
    pct: int
    # S and A shares of this token, at full precision; null when lifecycle is settled (nobody holds tokens) or
    # when not counted.
    shares: float | None
    # The most one S or A wallet holds of this token, in USD at full precision. Published while lifecycle is live
    # and usd > 0; null otherwise.
    top_wallet_usd: float | None
    # The wallet behind top_wallet_usd; null whenever top_wallet_usd is null.
    top_wallet: GameSharpMoneyTopWallet | None
    # Wallets holding this token, by grade: usd counts s and a. On a settled game, the wallets that held this
    # token and redeemed it in profit.
    wallets: GameSharpMoneyWallets


class GameSharpMoneyVerdict1(TypedDict):
    kind: Literal["no_sharp_money"]


class GameSharpMoneyVerdict2(TypedDict):
    kind: Literal["all_on"]
    label: str


class GameSharpMoneyVerdict3(TypedDict):
    kind: Literal["split"]


class GameSharpMoneyVerdict4(TypedDict):
    kind: Literal["leans"]
    label: str
    pct: int


class GameSharpMoneyVerdict5(TypedDict):
    kind: Literal["fades"]
    label: str
    pct: int


class GameSharpMoneyVerdict6(TypedDict):
    kind: Literal["unavailable"]


class GameSharpMoneyVerdict7(TypedDict):
    divergence_pts: int
    kind: Literal["leans_over_price"]
    label: str


class GameSharpMoneyVerdict8(TypedDict):
    kind: Literal["no_clear_lean"]


class GameSharpMoneyVerdict9(TypedDict):
    kind: Literal["withheld"]


GameSharpMoneyVerdict = Union[GameSharpMoneyVerdict1, GameSharpMoneyVerdict2, GameSharpMoneyVerdict3, GameSharpMoneyVerdict4, GameSharpMoneyVerdict5, GameSharpMoneyVerdict6, GameSharpMoneyVerdict7, GameSharpMoneyVerdict8, GameSharpMoneyVerdict9]


class GameSharpMoneyAtKickoff1(TypedDict):
    # Format: date-time.
    as_of: str
    outcomes: list[GameSharpMoneyAtKickoff1OutcomesItem]
    total_usd: float
    trader_count: int
    verdict: GameSharpMoneyVerdict
    money_grades: list[Literal["S", "A", "B", "C", "D", "F"] | str]
    no_lean_reason: Literal["aligned", "divided", "too_few_wallets"] | str | None
    # Direct No USD of money_grades held against outcomes on a three-way (1X2) game at as_of, at full precision
    # (#37336, #39538); outcomes[].no_usd sums to it. null on two-way games and on three-way snapshots recorded
    # before ...
    no_total_usd: float | None


class GameSharpMoneyAtKickoff1OutcomesItem(TypedDict):
    is_leader: bool
    label: str
    pct: int
    side: Literal["home", "draw", "away"] | str | None
    usd: float
    # Direct No USD of money_grades held against this outcome on a three-way (1X2) game at as_of, at full
    # precision (#37336, #39538); null on two-way games and on three-way snapshots recorded before generation 4.
    no_usd: float | None


class GameSharpMoneySinceStart1(TypedDict):
    # Format: date-time.
    as_of: str
    bought_usd: float
    # Format: date-time.
    last_trade_at: str | None
    outcomes: list[GameSharpMoneySinceStart1OutcomesItem]
    # Format: date-time.
    since: str
    trader_count: int
    verdict: GameSharpMoneyVerdict
    no_lean_reason: Literal["aligned", "divided", "too_few_wallets"] | str | None


class GameSharpMoneySinceStart1OutcomesItem(TypedDict):
    avg_buy_price: float | None
    bought_usd: float
    is_leader: bool
    label: str
    pct: int
    side: Literal["home", "draw", "away"] | str | None


class _GameVolumeRequired(TypedDict):
    # The volume at full precision, in unit.
    value: float
    # The Polymarket API behind the figure. polymarket_data: the Data API's live volume. gamma: the Gamma API.
    # With basis game_lines, a gamma figure is the sum over Gamma's game card, where each market counts the higher
    # of ...
    source: Literal["polymarket_data", "gamma"] | str
    # How long after observed_at 0xinsider treats the figure as current: 60 or 300 by source and basis, or 3600
    # for an older figure kept because a later read of the same total was lower or missing (a cumulative volume
    # never ...
    fresh_for_seconds: int


class GameVolume(_GameVolumeRequired, total=False):
    """A game's traded volume as Polymarket reports it, read by the sports board or, for a game read from
    its stored record, summed from its markets' stored volumes, with no request-time provider call. A
    one-side taker share count, the number Polymarket's own pages print behind a dollar sign, not the
    cash that changed hands."""
    # taker_shares: cumulative one-side taker volume in shares. One share pays $1 at settlement, so this is not
    # cash traded. Omitted only on a figure observed before units were recorded; never assume cash.
    unit: Literal["taker_shares"]
    # game_lines: the game volume Polymarket's game page states, summed over the game's own lines. event_total:
    # the whole event's volume, stated when no game volume was readable. The two can differ in either direction.
    # ...
    basis: Literal["game_lines", "event_total"] | str
    # When 0xinsider read the figure from the provider, never a provider-authored timestamp. For a gamma figure,
    # the time of the Gamma read that composed the total; a market counted at a volume we recorded earlier was
    # read ...
    observed_at: str


class _GameTournamentRequired(TypedDict):
    # The provider competition label that selected this edition, verbatim, for example "Erste Bank Open,
    # Qualification".
    label: str
    # The edition's tour.
    tour: Literal["atp", "wta", "itf"] | str
    # The year of the edition.
    edition_year: int
    # The edition's first official day, inclusive (YYYY-MM-DD). A qualifying match can be played up to two days
    # before it. Format: date.
    starts_on: str
    # The edition's last official day, inclusive (YYYY-MM-DD). Format: date.
    ends_on: str
    # The official tournament, tour, federation or time-zone pages the facts were taken from.
    source_urls: list[str]
    # When those pages were checked: a catalogue verification date, not a score or price clock. Format: date.
    checked_on: str


class GameTournament(_GameTournamentRequired, total=False):
    """The tennis tournament edition a game belongs to, curated from official ATP, WTA and ITF pages
    (source_urls), never from Polymarket, which supplies the competition label and tour only. Selected
    by the game's provider competition label, the one tour both players carry, and the kickoff's day at
    the venue. A fact no official page states is omitted."""
    # The match's draw. qualification when the provider competition label carries Polymarket's qualifying mark (",
    # Qualification", which 0xinsider also applies when Polymarket flags an ATP Challenger qualifying fixture);
    # main ...
    draw: Literal["main", "qualification"] | str
    # The edition's verified category, for example "ATP Masters 1000", "ATP Challenger 50", "WTA 1000" or "ITF
    # M25". Omitted when no official page states it.
    tier: str
    # The verified venue city and country. Omitted when no official page states it.
    location: GameTournamentLocation
    # The venue's IANA time zone, for example "Europe/Rome". Format the venue's local time with it; it carries the
    # daylight-saving rules. Omitted when the venue is unverified.
    timezone: str


class GameTournamentLocation(TypedDict):
    """A verified tournament venue."""
    city: str
    country: str
    # ISO 3166-1 alpha-2, for example "IT".
    country_code: str


class _GameMapStateRequired(TypedDict):
    # available: maps holds the series' maps. unavailable: there is no map reading to serve; reason says why.
    # not_applicable: the series has no per-map state to read: it has not started, or it is a single-map series
    # whose map ...
    availability: Literal["available", "unavailable", "not_applicable"] | str


class GameMapState(_GameMapStateRequired, total=False):
    """The per-map state of an esports series, read from 0xinsider's stored composition of Polymarket's
    per-map breakdown (the GRID data behind Polymarket's own esports scoreboard), which 0xinsider checks
    against the series score every 5 to 10 seconds while the series is in play. No provider is read for
    this response. maps is present only when availability is available; a series with no map reading
    says why in reason and never carries an empty or guessed list."""
    # Why maps is absent. not_started: the series has not started. single_map_series: a best-of-1, or a series
    # that ended after one map; competitors[].score is that map's result. no_map_reading: no per-map reading is
    # stored: ...
    reason: Literal["not_started", "single_map_series", "no_map_reading", "reading_unavailable", "reading_disagrees", "sides_unbound", "store_unavailable"] | str
    # The series' maps in order: every finished map, then the map in play. Empty only while no map has finished or
    # started. Present only when availability is available.
    maps: list[GameMap]
    # The number of the map in play, the last entry of maps. Omitted when no map is in play: before the series,
    # after it, and while the deciding map has been played but the provider has not yet ended the series.
    current_map: int
    # How complete the stored score is: full when it parsed and no map reading was unavailable or disagreed with
    # the series score; partial when one was; unavailable when the provider score did not parse. Omitted when no
    # ...
    quality: Literal["full", "partial", "unavailable"] | str
    # When the per-map reading behind this state was taken, never this response's clock. It dates the finished
    # maps. A later reading that changed nothing does not move it, so it can stay minutes old through a whole map
    # in ...
    observed_at: str
    # Seconds from observed_at to the response's as_of, measured as freshness.scores_age_seconds is; 0 when the
    # reading is newer than as_of. The age of the finished maps' reading, not of the map in play's score: read ...
    age_seconds: int


class _GameMapRequired(TypedDict):
    # The map's number in the series, 1 for the first. Polymarket's breakdown names no map, so the number is its
    # identity.
    number: int
    # finished: played to its end. current: the map in play, 0-0 before its first round.
    state: Literal["finished", "current"] | str
    # Each competitor's score in this map, in competitors order: rounds in CS2 and Valorant, kills in League of
    # Legends and Dota 2.
    scores: list[int]


class GameMap(_GameMapRequired, total=False):
    """One map of an esports series."""
    # Each competitor's result in this map, in competitors order. Kills do not decide a League of Legends or Dota
    # 2 map, so read the winner here, never from scores. Present on a finished map whose winner is known; omitted
    # on ...
    results: list[Literal["win", "loss"] | str]


class GamesCoverage(TypedDict):
    """What this deployment covers, published with every page so a client never has to guess whether an
    empty list means no games or no coverage."""
    # Canonical sport buckets served, sorted.
    sports: list[str]
    # League tags served, sorted. EuroLeague is euroleague, NCAA men's college basketball cbb, NCAA women's
    # college basketball cwbb and Turkey's Basketbol Super Ligi bkbsl, all under the Basketball sport bucket. Any
    # other ...
    leagues: list[str]
    # Scopes whose source half was unavailable for this read, as <sport>:<half>. Empty means every scope answered.
    sources_unavailable: list[str]


class GetGameResponse(TypedDict):
    object: Literal["game"]
    data: SingleGame
    # When this read assembled the catalog. Per-source vintage is on freshness. Format: date-time.
    as_of: str
    meta: ResponseMeta


class _SingleGameRequired(TypedDict):
    object: Literal["game"]
    # The game's identity, for example mlb-mil-cin-2026-06-22. The same key the live_sports_updated webhook pulse
    # carries and the same key /api/v1/games/{event_slug} takes.
    event_slug: str
    status: GameStatus
    # Both sides, in the provider's own order. That order states no home or away: Polymarket lists the away team
    # first in US leagues and the home team first in soccer. Read a market's side for home and away. Empty when
    # the ...
    competitors: list[GameCompetitor]
    # Whether this read includes a market classified as paying on a draw, including the independent draw leg of a
    # soccer 1X2 event or of a cricket match that can end in a draw. Read this instead of assuming a two-outcome
    # ...
    draw_offered: bool
    # The game's winner markets the sports board binds to its sides (the moneyline, or the three legs of a game
    # that can end in a draw: a soccer 1X2 event, or a Test or first-class cricket match), ordered by
    # condition_id. ...
    markets: list[GameMarket]
    freshness: GameFreshness
    coverage: GameCoverage
    # The game's page on 0xinsider.
    url: str


class SingleGame(_SingleGameRequired, total=False):
    """One game as GET /api/v1/games/{event_slug} returns it: the Game object GET /api/v1/games lists,
    without sharp_money, which only that list fills, on expand=sharp_money. GET
    /api/v1/games/{event_slug}/sharp-money reads one game's sharp money."""
    # The provider's Gamma gameId, as a string. Omitted when the canonical owner has no single value for this
    # slug: the provider stamps one gameId across an event's derivative siblings, so an ambiguous read is reported
    # as ...
    game_id: str
    # The canonical sport bucket, for example Soccer or Table Tennis. Omitted when neither the board scope nor the
    # provider category names one.
    sport: str
    # The league tag, for example nfl or epl. Omitted for a sport served as one whole bucket with no league scope.
    league: str
    # The provider's event title, served while the board carries the game. Omitted when the provider sent none,
    # and on a game served from its stored record (freshness.source stored), which keeps no event title;
    # competitors ...
    title: str
    # Kickoff in UTC, as the provider supplied it. Omitted when the provider published none; coverage.schedule
    # then reads unavailable. Format: date-time.
    scheduled_at: str
    # The esports series length, for example Bo3. Omitted for everything else.
    series_format: str
    # The game's traded volume, with its source, basis, unit and observation clock. A client can rank or filter
    # games by volume.value. A live or upcoming game carries the figure the sports board holds for it. A game read
    # from ...
    volume: GameVolume
    # A tennis game's tournament edition: its tier, city and country, venue time zone and official dates, from
    # 0xinsider's reviewed registry, the same facts the game's page states. Omitted outside tennis, on a game read
    # from ...
    tournament: GameTournament
    # An esports series' maps, each with its score per competitor and its result, the map in play, and when the
    # reading behind them was taken. The same per-map state the game's page shows. Present on every esports game,
    # ...
    map_state: GameMapState


class _ListGameMarketsResponseRequired(TypedDict):
    data: list[ListGameMarketsResponseDataItem]
    event_slug: str
    families: list[ListGameMarketsResponseFamiliesItem]
    has_more: bool
    meta: ResponseMeta
    object: str
    # The game's main full-game spread and main total: the one line of each ladder the 0xinsider sports board
    # prints, as the board chose them: its build before kickoff, and the same rule on each line's live order book
    # while ...
    main_lines: ListGameMarketsResponseMainLines


class ListGameMarketsResponse(_ListGameMarketsResponseRequired, total=False):
    next_cursor: str


class _ListGameMarketsResponseDataItemRequired(TypedDict):
    condition_id: str
    event_slug: str
    id: str
    outcomes: list[ListGameMarketsResponseDataItemOutcomesItem]
    status: str
    settlement: ListGameMarketsResponseDataItemSettlement
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # an ...
    protocol_version: Literal["v1", "v2"] | str
    # Polymarket's reported cumulative volume of the market, as 0xinsider stores it: the figure Gamma's volumeNum
    # and the Data API's /v2/live-volume state, refreshed about every 5 minutes while the market trades and set to
    # ...
    volume: ListGameMarketsResponseDataItemVolume1 | None


class ListGameMarketsResponseDataItem(_ListGameMarketsResponseDataItemRequired, total=False):
    group_item_title: str
    line: float
    line_outcome_index: int
    negative_risk: bool
    platform: str
    slug: str
    sports_market_type: str
    title: str
    sharp_money: ListGameMarketsResponseDataItemSharpMoney
    trading_terms: ListGameMarketsResponseDataItemTradingTerms
    # Polymarket's own text for the market, verbatim, the rules it resolves by: on a game market, the outcome each
    # result resolves to, whether overtime counts, and the date past which a game that has not started or was ...
    description: str | None


class _ListGameMarketsResponseDataItemOutcomesItemRequired(TypedDict):
    index: int


class ListGameMarketsResponseDataItemOutcomesItem(_ListGameMarketsResponseDataItemOutcomesItemRequired, total=False):
    label: str
    token_id: str
    quote: ListGameMarketsResponseDataItemOutcomesItemQuote


class ListGameMarketsResponseDataItemOutcomesItemQuote(TypedDict):
    best_ask: float | None
    best_bid: float | None
    # Format: date-time.
    book_observed_at: str | None
    price: float | None
    price_basis: Literal["midpoint", "last_trade"] | str | None
    # Format: date-time.
    price_observed_at: str | None
    status: Literal["observed", "no_orderbook", "unavailable"] | str
    book_unavailable_reason: Literal["cache_miss", "stream_capacity", "no_orderbook", "missing_provider_token_id", "not_streamed", "cache_unavailable"] | str | None
    book_source: Literal["clob_stream", "clob_rest"] | str | None
    book_depth_within_2c: ListPropsResponseDataItemOutcomesItemQuoteBookDepthWithin2c1 | None


class ListGameMarketsResponseDataItemSharpMoney(TypedDict):
    # Format: date-time.
    money_as_of: str | None
    outcomes: list[ListGameMarketsResponseDataItemSharpMoneyOutcomesItem]
    status: Literal["computed", "not_computed", "unavailable"] | str
    trader_count: int | None


class ListGameMarketsResponseDataItemSharpMoneyOutcomesItem(TypedDict):
    index: int
    usd: float
    wallets: ListGameMarketsResponseDataItemSharpMoneyOutcomesItemWallets


class ListGameMarketsResponseDataItemSharpMoneyOutcomesItemWallets(TypedDict):
    a: int
    b: int
    s: int


class ListGameMarketsResponseDataItemSettlement(TypedDict):
    # Format: date-time.
    expected_settlement_time: str | None
    # Format: date-time.
    observed_at: str | None
    oracle_status: str | None
    payouts: list[int] | None
    proposed_answer: Literal["split", "too_early", "outcome_0", "outcome_1"] | str | None
    # Format: date-time.
    resolved_at: str | None
    result: Literal["outcome", "split", "partial"] | str | None
    settled: bool | None
    settlement_time_basis: str | None
    status: Literal["observed", "not_posed", "unavailable"] | str
    was_disputed: bool | None
    winning_outcome_index: int | None
    # Format: date-time.
    oracle_updated_at: str | None


class _ListGameMarketsResponseDataItemTradingTermsRequired(TypedDict):
    fee_schedule: ListGameMarketsResponseDataItemTradingTermsFeeSchedule1 | None
    fees_enabled: bool | None
    # Format: date-time.
    observed_at: str | None
    reward_allocations: list[ListGameMarketsResponseDataItemTradingTermsRewardAllocationsItem] | None
    rewards_max_spread: float | None
    rewards_min_size: float | None
    seconds_delay: int | None
    status: Literal["observed", "not_listed", "unavailable"] | str
    tick_size: float | None
    min_order_size_shares: float | None
    accepting_orders: bool | None


class ListGameMarketsResponseDataItemTradingTerms(_ListGameMarketsResponseDataItemTradingTermsRequired, total=False):
    # Where an order on this market is signed and which balance it draws on, from the row's protocol_version and
    # negative_risk: Polymarket's order-signing table, not the Gamma record, so it is present whatever status
    # says. ...
    trading: ListGameMarketsResponseDataItemTradingTermsTrading


class ListGameMarketsResponseDataItemTradingTermsFeeSchedule1(TypedDict):
    exponent: float | None
    rate: float | None
    rebate_rate: float | None
    taker_only: bool | None


class ListGameMarketsResponseDataItemTradingTermsRewardAllocationsItem(TypedDict):
    end_date: str | None
    rewards_amount: float | None
    rewards_daily_rate: float | None
    start_date: str | None


class ListGameMarketsResponseDataItemTradingTermsTrading(TypedDict):
    """Where an order on this market is signed and which balance it draws on, from the row's
    protocol_version and negative_risk: Polymarket's order-signing table, not the Gamma record, so it is
    present whatever status says. The EIP-712 domain name is Polymarket CTF Exchange and the chain id
    137 on both protocols. Absent on a v1 market whose negative_risk is not stored."""
    # The CLOB asset_type of the market's positions on a balance or allowance read: CONDITIONAL on a v1 market,
    # CONDITIONAL-V2 on a v2 market.
    balance_asset_type: Literal["CONDITIONAL", "CONDITIONAL-V2"] | str
    # The EIP-712 domain version of an order: 2 on a v1 market, 3 on a v2 market. Not the market's
    # protocol_version.
    eip712_domain_version: Literal["2", "3"] | str
    # The exchange an order is signed for: ctf_exchange_v2 or neg_risk_ctf_exchange_v2 on a v1 market, by its
    # negative_risk; exchange_v3 on every v2 market.
    exchange: Literal["ctf_exchange_v2", "neg_risk_ctf_exchange_v2", "exchange_v3"] | str
    # The domain's verifyingContract, the exchange's Polygon address: 0xE111180000d2663C0091e4f400237545B87B996B
    # (CTF Exchange), 0xe2222d279d744050d28e00520010520000310F59 (Neg Risk CTF Exchange) or ...
    verifying_contract: str


class ListGameMarketsResponseDataItemVolume1(TypedDict):
    # taker_shares: cumulative one-side (taker) volume in shares, never dollars.
    unit: str
    # The figure at full precision.
    value: float


class _ListGameMarketsResponseFamiliesItemRequired(TypedDict):
    active: int
    markets: int
    # The sum of the volume of this type's markets across the whole event, whatever the filters, in the same unit.
    # null when any of those markets has no stored volume, so a sum is never partial.
    volume: ListGameMarketsResponseFamiliesItemVolume1 | None


class ListGameMarketsResponseFamiliesItem(_ListGameMarketsResponseFamiliesItemRequired, total=False):
    sports_market_type: str


class ListGameMarketsResponseFamiliesItemVolume1(TypedDict):
    # taker_shares: cumulative one-side (taker) volume in shares, never dollars.
    unit: str
    # The sum at full precision.
    value: float


class ListGameMarketsResponseMainLines(TypedDict):
    """The game's main full-game spread and main total: the one line of each ladder the 0xinsider sports
    board prints, as the board chose them: its build before kickoff, and the same rule on each line's
    live order book while the game is in play. The rule: Polymarket's spreadsMainLine or totalsMainLine
    when it names a quoted line, else the quoted line priced nearest even (outcome 0 nearest 0.5; ties
    to the more traded line). The game's, like families: no filter or cursor changes it. No price: read
    the market's row with expand=quotes, or its snapshot."""
    # When the books the choice was made from were last known current; null when status is unavailable. Once the
    # game has kicked off they are chosen again from live order books about every 20 seconds and dated by the
    # oldest ...
    chosen_at: str | None
    # The main full-game spread (sports_market_type spreads): id, condition_id and line as read when chosen, then
    # title, line_outcome_index and status from the market's row. null when Polymarket listed no quoted spread for
    # ...
    spread: GameMainLine | None
    # available: the board chose them as of chosen_at, and a null line means Polymarket listed no quoted line of
    # that family then. unavailable: no board build in the last two hours held this game (settled, not yet on a
    # board, ...
    status: Literal["available", "unavailable"] | str
    # The main full-game total (sports_market_type totals), by the same rule with totalsMainLine; the same fields
    # as spread. null when Polymarket listed no quoted total for the game at chosen_at, or when status is
    # unavailable.
    total: GameMainLine | None


class _GameMainLineRequired(TypedDict):
    condition_id: str
    # The mkt_-prefixed market id, as on its row in data.
    id: str
    # The provider's line, verbatim, as the build read it (-7.5, 222.5).
    line: float


class GameMainLine(_GameMainLineRequired, total=False):
    """One main line of a game, as the 0xinsider sports board's build chose it: the market the board prints
    in that column (#37701). The side a spread line belongs to is in title and line_outcome_index; the
    outcomes and their token ids are on the market's row in data, and id reads the market anywhere else."""
    # The outcome index line belongs to, from the market's row; absent when the provider does not orient it or
    # this read holds no row for the market.
    line_outcome_index: int
    # The row's status now: closed means the line closed after it was chosen, and the next board build chooses
    # again. Absent when this read holds no row for the market.
    status: str
    # The market's title from its row (Spread: Lakers (-7.5)); absent when this read holds no row for the market.
    title: str


class GetGameSharpMoneyResponse(TypedDict):
    object: Literal["game_sharp_money"]
    data: GameSharpMoney
    meta: ResponseMeta


class ListGameTradesResponse(TypedDict):
    object: Literal["list"]
    # Newest first.
    data: list[GameTrade]
    # Always false: the list is the game's newest limit fills, not a walk. Poll again for newer fills.
    has_more: bool
    # The game the rows were read for, lowercased.
    event_slug: str
    # true when the rows are the game's last complete read, served because its refresh is running late: on a
    # Protocol V2 game, once that read is more than 29 seconds old. false on a V2 game means a read made in the
    # last 29 ...
    source_stale: bool
    # RFC 3339 timestamp dating the underlying source copy the rows came from. Tracks the live stream stamp for
    # stream-covered games, or Polymarket's origin answer time computed from CloudFront Date and Age headers (up
    # to 300 ...
    source_as_of: str | None
    meta: ResponseMeta


class GameTrade(TypedDict):
    """One fill in a game, as the game page's activity list shows it."""
    # Stable fill identity: {transaction_hash}:{token_id}:{wallet}:{shares}. Deduplicate on it across polls.
    id: str
    # When the fill happened, to the second. Format: date-time.
    traded_at: str
    # The provider's side of the fill.
    side: Literal["BUY", "SELL"] | str
    # The traded outcome's label; null when the provider named none.
    outcome: str | None
    # 0 for the first (Yes) outcome token, 1 for the second (No); null when the provider did not say.
    outcome_index: int | None
    # Fill price, 0 to 1.
    price: float
    # Shares filled.
    shares: float
    # USDC notional of the fill.
    size_usd: float
    # The signed handicap the fill's side carries on a spread line, for example -1.5 or 1.5; null off spreads.
    point: float | None
    trader: GameTradeTrader
    market: GameTradeMarket


class GameTradeTrader(TypedDict):
    # Lowercase proxy wallet.
    address: str
    # The name the site shows: the 0xinsider username, else the provider's name or pseudonym, else the shortened
    # address.
    display_name: str
    # The trader's grade today; null for an ungraded or untracked wallet.
    grade: Literal["S", "A", "B", "C", "D", "F", None] | str | None
    # Polymarket avatar URL (profileImage); null when none.
    profile_image_url: str | None


class GameTradeMarket(TypedDict):
    # The market's v1 id, mkt_ plus the condition_id.
    id: str
    # The raw provider condition_id.
    condition_id: str
    # The market's question.
    title: str | None
    # The market's page slug.
    slug: str | None
    # The market's name within the game, for example Draw, O/U 2.5, First to Score: CD Guadalajara, Game 2: Any
    # Player Quadra Kill.
    line_label: str | None


class GetGameHoldersResponse(TypedDict):
    object: Literal["game_holders_batch"]
    data: list[BatchGameHoldersItem]
    meta: BatchResponseMeta


class _BatchGameHoldersItemRequired(TypedDict):
    # Zero-based request index. Duplicate inputs keep separate result rows.
    index: int
    input: str
    status: Literal["ok", "error"] | str


class BatchGameHoldersItem(_BatchGameHoldersItemRequired, total=False):
    data: GameHoldersItem
    error: ApiErrorBody


class _GameHoldersItemRequired(TypedDict):
    # The roster's top holders by current value, at most limit.
    data: list[MarketHolder]
    # More graded holders than limit: page them on GET /api/v1/market/{condition_id}/holders.
    has_more: bool
    # Graded holders in the roster, across every page.
    total: int
    market: MarketHoldersMarket
    scan: MarketHoldersScan
    totals: MarketHoldersTotals
    # When this roster was computed. A fresh cached roster is at most 60 seconds old; a stale one at most 15
    # minutes. On as_of=kickoff it is the capture, as_of.captured_at. Format: date-time.
    computed_at: str
    # true when the roster came from the cache.
    cached: bool
    # true when the market had no fresh roster at the batch deadline and this is the last roster published for it,
    # up to 15 minutes old (read computed_at). The fresh one is still computing, so a read a few seconds later ...
    stale: bool


class GameHoldersItem(_GameHoldersItemRequired, total=False):
    """One market of a game holders batch: GET /api/v1/market/{condition_id}/holders unfiltered and cut to
    the batch limit."""
    # When the daily pass behind the rows' category win records and price edges began: the oldest any row's record
    # or edge can be. A row recounted since carries its own. Absent when no row of the roster carries a price edge
    # ...
    category_records_as_of: str
    as_of: HoldersAsOf
    data_quality: DataQuality


class GetInsiderRadarFlagResponse(TypedDict):
    object: Literal["radar_flag"]
    data: SuspiciousTrade
    meta: ResponseMeta


class GetEventReplaySinceResponse(TypedDict):
    object: Literal["event_replay"]
    data: list[EventReplayEvent]
    has_more: bool
    next_cursor: str
    meta: EventReplayMeta


class _EventReplayEventRequired(TypedDict):
    # Opaque event identity: the ef_-encoded whale_alerts.id, stable across cursor formats. Deduplicate on this,
    # never on cursor or sequence.
    id: str
    type: Literal["whale_trades_inserted"]
    # Cursor positioned at this event: its (inserted_xid, id) commit-order position. Store the page's next_cursor
    # to continue; this one resumes from exactly this event.
    cursor: str
    # whale_alerts.id of the event. Not monotonic across a replay: events arrive in commit order, so a lower id
    # can follow a higher one when its write finished later. Order and resume by cursor, deduplicate by id.
    sequence: int
    # Format: date-time.
    published_at: str
    # What the event announces. Every field is present on every event; a field added later is additive, so a
    # client tolerates keys it does not know.
    payload: EventReplayEventPayload
    source: EventReplaySource
    freshness: EventReplayFreshness


class EventReplayEvent(_EventReplayEventRequired, total=False):
    # Present only with expand=trade: the base trade fields for this row, read at request time from one query per
    # page. GET /api/v1/large-trades/{id} adds counterparty_analysis; replay does not include it. traded_at, side,
    # ...
    trade: LargeTrade | None


class EventReplayEventPayload(TypedDict):
    """What the event announces. Every field is present on every event; a field added later is additive, so
    a client tolerates keys it does not know.

    The API sends keys beyond the ones listed here; read them from the value as a plain mapping
    (``cast(dict[str, Any], value)``)."""
    # Whale trades this event announces. One event is minted per stored whale trade, so this is 1.
    count: int
    # The raw whale_alerts.id of the trade, the same number as sequence. GET /api/v1/whale-trades/{id} accepts it
    # and returns the trade with its wallet, grade, size, price and market.
    whale_alert_id: int
    # The Polymarket condition id of the market the trade was in.
    condition_id: str
    # 0xinsider's numeric id for the wallet's trader row. It is not the trd_ id, which is derived from the
    # address; read the address and grade from the whale trade.
    trader_id: int
    # Provider discriminator. Polymarket only.
    platform: Literal["polymarket"]


class EventReplaySource(TypedDict):
    kind: Literal["local_durable_replay"]
    producer_family: Literal["whale_trades"]
    owner: Literal["whale_alerts"]
    provider_fetch_at_request_time: Literal[False]


class EventReplayFreshness(TypedDict):
    status: Literal["observed"]
    # Format: date-time.
    observed_at: str


class EventReplayMeta(TypedDict):
    # Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    # accounting row and its log lines.
    request_id: str
    cached: bool
    # Advisory request weight (relative compute cost). 1 for simple reads; higher for heavier endpoints. Not a
    # credit/price.
    cost: int
    replay: EventReplayMetaReplay
    retention: EventReplayMetaRetention
    completeness: EventReplayMetaCompleteness


class _EventReplayMetaReplayRequired(TypedDict):
    # The request cursor in canonical form (an id-only cursor is re-encoded), or the zero position when omitted.
    from_cursor: str
    # Identical to next_cursor. After a full page, the cursor of the last event; after a page that is not full,
    # the commit horizon itself, since every row below it, matching or not, has been examined. An empty page
    # therefore ...
    to_cursor: str
    # whale_alerts.id component of the request cursor (0 when omitted).
    from_sequence: int
    # whale_alerts.id of the last event on this page, or from_sequence when the page is empty. Can sit below the
    # position next_cursor encodes after a page that is not full.
    to_sequence: int
    # Events are ordered by the position at which their write became visible (whale_alerts.inserted_xid), then by
    # whale_alerts.id, and a page is bounded by the oldest write transaction still open when it was read. Before
    # ...
    ordering: Literal["commit_visibility_then_id_asc"]
    # True when committed whale-trade rows newer than this page's commit-visibility horizon exist. They are held
    # until every older write transaction has finished and are served on a later request, so a caught_up page with
    # ...
    pending_beyond_horizon: bool
    # The expansions applied to every event on this page; empty when none.
    expand: list[Literal["trade"]]


class EventReplayMetaReplay(_EventReplayMetaReplayRequired, total=False):
    # The effective filter set this page ran with and next_cursor is bound to. Absent on an unfiltered walk.
    filters: EventReplayMetaReplayFilters


class EventReplayMetaReplayFilters(TypedDict, total=False):
    """The effective filter set this page ran with and next_cursor is bound to. Absent on an unfiltered
    walk."""
    # The trader parameter as given.
    trader: str
    # The raw provider condition id after mkt_ is stripped.
    condition_id: str
    min_grade: Literal["S", "A", "B", "C", "D", "F"] | str
    min_size: float
    min_grade_at_trade: Literal["S", "A", "B", "C", "D", "F"] | str


class EventReplayMetaRetention(TypedDict):
    status: Literal["durable_database"]
    retained_events: int
    cursor_expired: Literal[False]


class EventReplayMetaCompleteness(TypedDict):
    # complete: the page carries every durable event matching the filters after the cursor below the commit
    # horizon, up to limit. caught_up: nothing matching after the cursor is visible below the horizon; read ...
    status: Literal["complete", "caught_up"] | str
    reason: str


class _ListWebhooksResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[WebhookEndpoint]
    has_more: bool
    meta: ResponseMeta


class ListWebhooksResponse(_ListWebhooksResponseRequired, total=False):
    next_cursor: str
    total: int


class _WebhookEndpointRequired(TypedDict):
    # Format: int64.
    id: int
    object: Literal["webhook"]
    name: str
    # Format: uri.
    url: str
    event_types: list[WebhookEventType]
    trade_filters: LargeTradeSubscriptionFilters
    # The market_price_moved settings; null unless that event is subscribed.
    price_move_filters: PriceMoveSubscriptionFilters | None
    # The market_settled settings as stored, defaults filled in; null unless that event is subscribed.
    settlement_filters: SettlementSubscriptionFilters | None
    status: WebhookStatus
    # Format: date-time.
    verified_at: str | None
    # Format: date-time.
    verification_token_expires_at: str
    failure_count: int
    # Format: date-time.
    created_at: str
    # Format: date-time.
    updated_at: str
    retry_policy: WebhookRetryPolicy
    secret_rotation: WebhookSecretRotation


class WebhookEndpoint(_WebhookEndpointRequired, total=False):
    # Returned only on create, immediate rotate-secret, staged rotate-secret/prepare, or staged rotate-
    # secret/activate. Never returned by list, get, update, delete, verify, or retire.
    signing_secret: str
    verification: WebhookVerification


WebhookEventType = Union[Literal["large_trade_inserted_v2", "large_trades_inserted", "whale_trades_inserted", "live_sports_updated", "trader_synced", "whale_trader_synced", "large_positions_updated", "wallet_grade_changed", "suspicious_trade_flagged", "insider_radar_flag_raised", "sharp_money_flow_detected", "smart_money_flow_detected", "export_job_ready", "export_job_failed", "export_job_expired", "export_job_cancelled", "market_price_moved", "market_settled", "pick_of_the_day_published", "pick_of_the_day_settled", "pick_of_the_day_withdrawn", "pick_of_the_day_backing_exited"], str]


class LargeTradeSubscriptionFilters(TypedDict, total=False):
    """All present fields narrow large_trade_inserted_v2 delivery. min_grade reads the payload's grade,
    observed at publication; min_grade_at_trade reads its grade_at_trade, the grade when the trade
    filled. Send one of the two, not both (400). An empty object matches every large trade."""
    # Raw provider condition ID or mkt_-prefixed market ID.
    condition_id: str
    # Polymarket wallet address; matching is case-insensitive.
    wallet: str
    # S is best; ungraded trades do not match. Reads the wallet's grade when the trade was published, which for a
    # backfilled trade can be hours after the fill.
    min_grade: Literal["S", "A", "B", "C", "D", "F"] | str
    # S is best. Reads grade_at_trade, the grade the trader held when the trade filled; only a trade whose
    # grade_at_trade_status is graded matches. The same basis as min_grade_at_trade on GET /api/v1/large-trades
    # and GET ...
    min_grade_at_trade: Literal["S", "A", "B", "C", "D", "F"] | str
    # Positive USD notional as an exact decimal string.
    min_size_usd: str


class _PriceMoveSubscriptionFiltersRequired(TypedDict):
    # Move threshold in whole cents of outcome 0's midpoint.
    min_move_cents: int
    # The window the move is measured over.
    window_seconds: Literal[60, 120, 300, 900] | int
    # Game phase when the move was detected. any includes unknown.
    phase: Literal["any", "pre_game", "in_play"] | str
    # Deliver only moves with concurrent_sharp_flow.detected true.
    require_concurrent_sharp_flow: bool


class PriceMoveSubscriptionFilters(_PriceMoveSubscriptionFiltersRequired, total=False):
    """Settings for market_price_moved: required when event_types includes it, refused (400) when it does
    not. A PATCH without it keeps the stored settings; removing the event clears them. A subscription
    receives at most one delivery per market per window: the one level step whose (previous_level_cents,
    level_cents] holds min_move_cents."""
    # One market only. Raw or mkt_-prefixed.
    condition_id: str
    # One Polymarket event (game) only.
    event_slug: str
    # Event slug league prefixes such as nba or epl, matched case-insensitively; any one matches.
    league: list[str]
    # Deliver only moves whose book_depth_within_2c is known and holds at least this many USD on each side. A move
    # with book_depth_within_2c null does not match.
    min_book_usd_within_2c: int


class SettlementSubscriptionFilters(TypedDict, total=False):
    """Settings for market_settled; every set field must match. Optional: subscribing without it stores
    {"sports_market_types": ["moneyline"]}, every market Polymarket labels moneyline, and sending it
    without the event is refused (400). That label is each head-to-head game's winner market, but in
    golf and other field events Polymarket labels every player market moneyline (winner, make the cut,
    round leader), so one tournament can send hundreds of states. Narrow it with leagues, which no
    market outside the list matches, including one whose league is null (a golf event slug that starts
    with a year, ..."""
    # Event slug league prefixes such as nba or epl, matched case-insensitively; any one matches. A polyv2 copy's
    # league is read after its polyv2 prefix. PGA Tour golf, whose event slugs start with the year, is pga.
    leagues: list[str]
    # Polymarket sportsMarketType values such as moneyline, spreads, totals or a prop type, matched case-
    # insensitively; any one matches, and * matches every type. Omitted, it is ["moneyline"], or ["*"] when
    # condition_ids ...
    sports_market_types: list[str]
    # Polymarket event (game) slugs; any one matches.
    event_slugs: list[str]
    # Market condition IDs, raw or mkt_-prefixed; any one matches.
    condition_ids: list[str]


WebhookStatus = Union[Literal["pending_verification", "active", "disabled"], str]


class WebhookRetryPolicy(TypedDict):
    max_attempts: Literal[8]
    terminal_status: Literal["dead_letter"]
    # Total wait from a delivery's first failed attempt to its last retry: 60, 120, 240, 480, 960, 1920 and 3600
    # seconds. A delivery still failing after that is dead_letter.
    retry_horizon_seconds: Literal[7380]
    # Consecutive failed attempts, across all of this endpoint's deliveries, after which the endpoint is disabled
    # and its queued deliveries are dead-lettered. Any successful attempt resets the count.
    disable_after_consecutive_failures: Literal[8]


class WebhookSecretRotation(TypedDict):
    # idle when no staged rotation exists, pending after prepare, and overlap after activate while both signing
    # secrets are accepted.
    status: Literal["idle", "pending", "overlap"] | str
    # When the previous signing secret stops being emitted and accepted. null outside the overlap phase. Format:
    # date-time.
    overlap_expires_at: str | None


class WebhookVerification(TypedDict):
    # One-time verification token returned only on create or URL change. Pass it to POST
    # /api/v1/webhooks/{id}/verify, which activates the endpoint only when the destination also answers the signed
    # webhook.verification ...
    token: str
    # Format: date-time.
    expires_at: str


class _CreateWebhookRequestRequired(TypedDict):
    name: str
    # Public HTTPS callback URL on the default port 443. Local, private, and internal targets are rejected, as is
    # any explicit port other than 443 and any URL carrying credentials. Each user's URLs are unique after ...
    url: str
    event_types: list[WebhookEventType]


class CreateWebhookRequest(_CreateWebhookRequestRequired, total=False):
    trade_filters: LargeTradeSubscriptionFilters
    price_move_filters: PriceMoveSubscriptionFilters
    settlement_filters: SettlementSubscriptionFilters


class CreateWebhookResponse(TypedDict):
    object: Literal["webhook"]
    data: WebhookEndpoint
    meta: ResponseMeta


class _ListWebhookEventsResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[WebhookEventDescriptor]
    has_more: bool
    meta: ResponseMeta


class ListWebhookEventsResponse(_ListWebhookEventsResponseRequired, total=False):
    next_cursor: str
    total: int


class WebhookEventDescriptor(TypedDict):
    """Self-describing entry in the webhook event catalog: the event type a subscriber lists in
    event_types, when it fires, the data payload shape, and whether it currently fires (active) or is
    reserved (dormant, subscribable but not yet delivered). Pro-only event types (large_trades_inserted,
    whale_trades_inserted, wallet_grade_changed, suspicious_trade_flagged, insider_radar_flag_raised,
    sharp_money_flow_detected, smart_money_flow_detected) only deliver to API keys on an active Pro
    subscription. Export lifecycle event types (export_job_ready, export_job_failed, export_job_expired,
    ..."""
    id: WebhookEventType
    # One-line description of when the event fires.
    description: str
    # Short description of the data payload object's shape.
    payload_shape: str
    # active: the event has a firing producer callsite. dormant: advertised and subscribable, but does not yet
    # enqueue any delivery.
    status: Literal["active", "dormant"] | str


class _ListWebhookDeliveriesResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[WebhookDelivery]
    has_more: bool
    meta: ResponseMeta


class ListWebhookDeliveriesResponse(_ListWebhookDeliveriesResponseRequired, total=False):
    next_cursor: str
    total: int


class _WebhookDeliveryRequired(TypedDict):
    # Format: int64.
    id: int
    object: Literal["webhook_delivery"]
    # Stable event id for this delivery; identical across retries of the same logical event.
    event_id: str
    event_type: WebhookEventType
    # Delivery lifecycle state (e.g. pending, delivered, dead_letter).
    status: str
    # Number of delivery attempts made so far.
    attempt_count: int
    # When the next delivery attempt is due, for a delivery whose status is pending or retry. null while an
    # attempt is in flight (processing) and once the delivery is terminal (delivered or dead_letter). Format:
    # date-time.
    next_attempt_at: str | None
    # Why next_attempt_at was scheduled: receiver_retry_after for an accepted Retry-After on a 408, 429, or 5xx
    # response; transient_failure for a network or ordinary transient retry; permanent_or_auth_failure for another
    # ...
    retry_schedule_reason: Literal["receiver_retry_after", "transient_failure", "permanent_or_auth_failure", "manual_redelivery", "configuration_changed", None] | str | None
    # Format: date-time.
    created_at: str


class WebhookDelivery(_WebhookDeliveryRequired, total=False):
    """Owner-scoped view of one webhook delivery attempt. Deliberately omits the request body and the
    endpoint signing secret: a delivery log never re-exposes the payload or any secret material."""
    # HTTP status code of the most recent delivery attempt. Omitted until a response (or transport error) has been
    # recorded.
    last_response_status: int
    # Short description of the most recent delivery failure. Omitted when the last attempt succeeded or none has
    # failed.
    last_error: str
    # When the delivery was first accepted by the destination. Omitted until a delivery succeeds. Format: date-
    # time.
    delivered_at: str


class RedeliverWebhookDeliveryResponse(TypedDict):
    object: Literal["webhook_delivery"]
    data: WebhookDelivery
    meta: ResponseMeta


class UpdateWebhookRequest(TypedDict, total=False):
    name: str
    # Replacement public HTTPS callback URL on the default port 443, validated and checked for uniqueness exactly
    # like the create url. HTTPS scheme/host case, trailing DNS dots and port 443 normalize; path/query case is
    # ...
    url: str
    event_types: list[WebhookEventType]
    trade_filters: LargeTradeSubscriptionFilters
    price_move_filters: PriceMoveSubscriptionFilters
    settlement_filters: SettlementSubscriptionFilters
    enabled: bool


class VerifyWebhookRequest(TypedDict):
    # The one-time token returned on create or on a url change. It is necessary but not sufficient: the
    # destination must also answer the signed webhook.verification challenge with a 2xx.
    verification_token: str


class GetHealthResponse(TypedDict):
    object: Literal["health"]
    data: GetHealthResponseData
    meta: ResponseMeta


class GetHealthResponseData(TypedDict):
    status: Literal["ok", "degraded", "down", "maintenance"] | str
    db: bool
    cache: bool
    subsystems: GetHealthResponseDataSubsystems


class GetHealthResponseDataSubsystems(TypedDict):
    # Whether the webhook outbox schema validated on this probe. false lowers status to degraded. true during a
    # maintenance window, when nothing is probed.
    webhook_compatibility: bool
    # Public-safe aggregate status for expected background job successful-completion heartbeats. Does not expose
    # Redis keys, job names, raw errors, provider payloads, wallet addresses, or condition IDs.
    background_jobs: GetHealthResponseDataSubsystemsBackgroundJobs


class GetHealthResponseDataSubsystemsBackgroundJobs(TypedDict):
    """Public-safe aggregate status for expected background job successful-completion heartbeats. Does not
    expose Redis keys, job names, raw errors, provider payloads, wallet addresses, or condition IDs."""
    status: Literal["ok", "degraded", "down", "not_checked"] | str
    checked: bool
    total: int
    healthy: int
    stale: int
    missing: int
    invalid: int
    unconfigured: int
    # Heavy-periodic jobs that are stale/missing/invalid while the heavy executor is disabled
    # (heavy_pipeline_control.executor_mode != 'active'), so this binary does not dispatch them. Observable but
    # expected; they never ...
    paused: int


class _CreateMcpJsonRpcResponseBodyRequired(TypedDict):
    # JSON-RPC protocol version; this server accepts 2.0.
    jsonrpc: Literal["2.0"]
    # MCP method to invoke.
    method: Literal["initialize", "notifications/initialized", "notifications/cancelled", "ping", "tools/list", "tools/call", "server/discover"]


class CreateMcpJsonRpcResponseBody(_CreateMcpJsonRpcResponseBodyRequired, total=False):
    # Request identifier, a string or a number, echoed exactly in one JSON-RPC response; a notification omits it
    # and receives an empty HTTP 202. A null id answers HTTP 400 with JSON-RPC error -32600.
    id: str | float
    # Method-specific MCP parameters.
    params: dict[str, Any]


class _CreateMcpJsonRpcResponseResponseRequired(TypedDict):
    jsonrpc: Literal["2.0"]
    id: str | float | None


class CreateMcpJsonRpcResponseResponse(_CreateMcpJsonRpcResponseResponseRequired, total=False):
    result: dict[str, Any]
    error: CreateMcpJsonRpcResponseResponseError


class _CreateMcpJsonRpcResponseResponseErrorRequired(TypedDict):
    code: int
    message: str


class CreateMcpJsonRpcResponseResponseError(_CreateMcpJsonRpcResponseResponseErrorRequired, total=False):
    # Optional JSON-serializable error data.
    data: dict[str, Any] | list[Any] | str | float | bool | None


class GetReportsResponse(TypedDict):
    object: Literal["report_snapshot"]
    data: ReportSnapshot
    meta: ResponseMeta


class ReportSnapshot(TypedDict):
    kind: Literal["daily", "weekly", "monthly"] | str
    # Format: date-time.
    generated_at: str
    source_range: ReportSourceRange
    snapshot: SnapshotState
    completeness: SnapshotCompleteness
    reconciliation: ReportReconciliation
    report: ReportPayload


class ReportSourceRange(TypedDict):
    # Format: date.
    start_date: str
    # Format: date.
    end_date: str
    timezone: Literal["UTC"]


class SnapshotState(TypedDict):
    # Immutable content version for a durable report identity; 0 for an ephemeral explicit weekly from/to range.
    # Format: int64.
    version: int
    # durable for canonical daily, ISO-week, and monthly snapshot identities; ephemeral for explicit weekly
    # from/to ranges, which are recomputed within a bounded 31-day window and never persisted.
    storage: Literal["durable", "ephemeral"] | str
    # final only for a body whose source read started at or after final_after (the UTC close of the range plus the
    # whale-trade ingestion budget). rolling for a live range and for a closed range still inside that budget:
    # such ...
    status: Literal["final", "rolling"] | str
    # Format: date-time.
    generated_at: str
    # For a rolling body, the UTC date on which a final body can first be built (the date of final_after); null
    # once final. Format: date.
    mutable_until: str | None
    # Whether the source range has ended on the UTC calendar. Closing is not finality: a closed range is rolling
    # until final_after.
    period_closed: bool
    # The instant a source read must start at or after to produce a final body: the range's UTC close plus 7,530
    # s, the whale-trade ingestion budget (p95 block lag gate plus the projection retry budget). Format: date-
    # time.
    final_after: str
    # When this body's source read started, the clock finality is judged on. null for a body stored before that
    # clock was recorded. Format: date-time.
    source_read_started_at: str | None


class SnapshotCompleteness(TypedDict):
    # complete only on a final body (snapshot.status final). partial for a live range and for a closed range whose
    # body was read before final_after; reason says which. empty when the range has no whale activity.
    status: Literal["complete", "partial", "empty"] | str
    reason: str
    expected_days: int
    # Canonical key since #16304; covered_days_with_whale_activity is its deprecated spelling, emitted beside it
    # with the same value until its sunset on 2027-02-01 (#29352).
    covered_days_with_large_trade_activity: int
    # Deprecated spelling of covered_days_with_large_trade_activity, emitted beside it with the same value. Sunset
    # 2027-02-01 (#29352): removed from V1 on that date; read covered_days_with_large_trade_activity.
    covered_days_with_whale_activity: int


class ReportReconciliation(TypedDict):
    volume_kind: Literal["local_whale_activity_volume"]
    # Where the whale volume in this report is read from: the column name `whale_alerts.usdc_notional_num`,
    # followed in parentheses by the reconciliation note the server attaches to it. The server has always sent the
    # note ...
    whale_volume_source: str
    notes: str


class ReportPayload(TypedDict):
    # Canonical key since #16304; total_whale_trades is its deprecated spelling, emitted beside it with the same
    # value until its sunset on 2027-02-01 (#29352).
    total_large_trades: int | None
    total_whale_trades: int | None
    # Canonical key since #16304; total_whale_volume is its deprecated spelling, emitted beside it with the same
    # value until its sunset on 2027-02-01 (#29352).
    total_large_trade_volume: float | None
    total_whale_volume: float | None
    biggest_trade_size: float | None
    active_traders: int | None
    # Canonical key since #16304; top_whale_trades is its deprecated spelling, emitted beside it with the same
    # value until its sunset on 2027-02-01 (#29352).
    top_large_trades: list[ReportLargeTrade] | None
    top_whale_trades: list[ReportLargeTrade] | None
    categories: list[ReportPayloadCategoriesItem] | None
    # Counts of current grades for distinct Polymarket traders with at least one whale alert in the report's
    # source date range. The grade is the current projection at snapshot materialization time, not a historical
    # grade at ...
    grade_distribution: list[ReportPayloadGradeDistributionItem] | None
    # Which markets the report counts. sports_and_esports: totals, categories, top trades and the grade cohort
    # cover sports and esports markets only. Every period that ends on or after 2026-10-21 and every custom
    # from/to ...
    market_scope: Literal["all_markets", "sports_and_esports"] | str


class ReportLargeTrade(TypedDict):
    # Provider outcome label for the traded side.
    outcome: str | None
    # Trade direction (BUY or SELL), not the outcome side.
    side: str | None
    # Market title.
    title: str | None
    # Trade size in USD.
    size: float | None
    # Trade price in provider [0, 1] units.
    price: float | None
    # The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the traded outcome; null when
    # unavailable (e.g. unsynced markets).
    token_id: str | None
    # Whale trade id. Format: int64.
    id: int | None
    # Trade timestamp (UTC). Format: date-time.
    trade_time: str | None
    # Provider market category.
    market_category: str | None
    # Always polymarket, or null when the row carries no stored value.
    platform: Literal["polymarket", None] | str | None
    # Trader display name, when known.
    name: str | None
    # Trader pseudonym, when no display name is known.
    pseudonym: str | None
    # Trader grade (S-F) at snapshot time.
    trader_grade: Literal["S", "A", "B", "C", "D", "F", None] | str | None
    # The trade's market. Null in a report body built before this field shipped in November 2026: a closed period
    # keeps the body it was built with.
    condition_id: str | None
    # The Polymarket protocol of the trade's market: v1 (CTF, ConditionalTokens) or v2 (Protocol V2), read from
    # condition_id. On a v2 market token_id is a V2 position id. Null when condition_id is null: the protocol is
    # ...
    protocol_version: Literal["v1", "v2"] | str | None


class ReportPayloadCategoriesItem(TypedDict):
    category: str | None
    large_trade_count: int | None
    whale_trade_count: int | None
    category_volume: float | None


class ReportPayloadGradeDistributionItem(TypedDict):
    grade: Literal["S", "A", "B", "C", "D", "F", None] | str | None
    count: int | None


class GetResolutionReportResponse(TypedDict):
    object: Literal["resolution_report"]
    data: ResolutionReport
    meta: ResponseMeta


class _ResolutionReportRequired(TypedDict):
    accuracy: float | None
    all_wallets_accuracy: float | None
    all_wallets_right: int | None
    all_wallets_wrong: int | None
    date: str | None
    generated_at: str | None
    grade_basis: Literal["at_resolution", "current"] | str | None
    market_scope: Literal["all_markets", "sports_and_esports"] | str
    markets_without_smart_positions: int | None
    no_consensus: int | None
    positions_grade_unknown: int | None
    positions_without_side: int | None
    smart_money_right: int | None
    smart_money_wrong: int | None
    source_updates_pending: bool
    time_basis_counts: ResolutionReportTimeBasisCounts1 | None
    total_resolved: int | None
    total_smart_pnl: float | None
    with_smart_positions: int | None
    # The grades whose positions the day scores, best first: ["S", "A"] for a day from 2026-11-24, ["S", "A", "B"]
    # for an earlier day, which keeps the wallets it was published with. Every count, the accuracy and each
    # market's ...
    scored_grades: list[Literal["S", "A", "B", "C", "D", "F"] | str]


class ResolutionReport(_ResolutionReportRequired, total=False):
    markets: list[ResolutionReportMarketsItem]
    # The weighted share the leading side needs for a call: 0.625 for a day from 2026-11-30, under which the
    # market counts as split. Absent for an earlier day, which calls any lead.
    consensus_min_share: float
    # true for a day from 2026-11-30: a wallet's NO buys on all three moneyline legs of a 1X2 game are a complete
    # set, which pays the same whatever the result, and its smallest leg is taken off each leg before the wallet's
    # ...
    complete_sets_stripped: bool


class ResolutionReportMarketsItem(TypedDict):
    all_wallets_right: bool | None
    category: str | None
    condition_id: str | None
    confidence: float | None
    event_slug: str | None
    out_of_product_scope: bool
    outcome_no: str | None
    outcome_yes: str | None
    # Format: date-time.
    report_at: str
    smart_consensus: str | None
    smart_right: bool | None
    smart_trader_count: int | None
    time_basis: Literal["polymarket_gamma_closed_time", "observed_resolution"] | str
    title: str | None
    total_smart_pnl: float | None
    traders: list[ResolutionReportMarketsItemTradersItem]
    weighted_no: float | None
    weighted_yes: float | None
    winning_outcome: int | None


class ResolutionReportMarketsItemTradersItem(TypedDict):
    address: str | None
    correct: bool | None
    cost: float | None
    grade: Literal["S", "A", "B", "C", "D", "F"] | str | None
    # Format: date-time.
    last_traded_at: str | None
    pnl: float | None
    side: str | None
    username: str | None


class ResolutionReportTimeBasisCounts1(TypedDict):
    observed_resolution: int
    polymarket_gamma_closed_time: int


class GetTraderExportSnapshotResponse(TypedDict):
    object: Literal["trader_export_snapshot"]
    data: TraderExportSnapshot
    meta: ResponseMeta


class TraderExportSnapshot(TypedDict):
    address: str
    # The markets the export file's trades and markets sections hold: sports and esports markets only.
    # counts.exported_markets, counts.estimated_trade_rows, counts.estimated_size_mb,
    # reconciliation.exported_market_cost_basis ...
    product_scope: Literal["sports_esports_v1"]
    # Format: date-time.
    generated_at: str
    source_range: ExportSourceRange
    completeness: ExportCompleteness
    reconciliation: ExportVolumeReconciliation
    counts: ExportCounts
    large_export_policy: LargeExportPolicy


class ExportSourceRange(TypedDict):
    # The first UTC day in the export file's pnl section, the wallet's sports and esports realized P&L by day: the
    # file's export_metadata.pnl_date_from. Null when that section has no day, including while pnl_series_status
    # is ...
    first_pnl_date: str | None
    # The last UTC day in the export file's pnl section: the file's export_metadata.pnl_date_to. Null when that
    # section has no day. Format: date.
    last_pnl_date: str | None
    # Whether the export file's pnl section holds the wallet's sports and esports day series, the file's
    # export_metadata.pnl_series_status. pending means 0xinsider has not computed the series yet: the dates are
    # null and ...
    pnl_series_status: Literal["ready", "pending"] | str
    # The latest trade in the wallet's sports and esports markets. Null when it has none. Format: date-time.
    latest_trade_at: str | None
    # Same instant as latest_trade_at: the latest activity of the markets the export holds. Format: date-time.
    latest_market_activity_at: str | None


class ExportCompleteness(TypedDict):
    status: Literal["complete", "partial", "empty"] | str
    reason: str
    sync_coverage: float


class ExportVolumeReconciliation(TypedDict):
    # Deprecated (#30499): always null since 2026-10-29. It held Polymarket's volume across every market of the
    # wallet, which reconciles nothing against the sports and esports exported_activity_volume; the key stays so
    # ...
    provider_lifetime_volume: float | None
    # Volume in USD, buys and sells, in sports and esports markets, each fill's size times its price with fees
    # excluded, summed over the wallet's stored daily volume rows (from the fills 0xinsider stores for the
    # wallet): the ...
    exported_activity_volume: float | None
    # Cost basis in USD summed over the wallet's sports and esports markets, the markets section of the export.
    exported_market_cost_basis: float
    # Always null. provider_lifetime_volume covered every market and exported_activity_volume sports and esports
    # markets only, so their difference measured nothing; the field stays so existing clients keep parsing the
    # object.
    provider_activity_volume_gap: float | None
    # Always null, for the same reason as provider_activity_volume_gap.
    activity_volume_coverage: float | None


class ExportCounts(TypedDict):
    # The days in the export file's pnl section, the wallet's sports and esports realized P&L by UTC day: the
    # file's export_metadata.pnl_rows, at most its earliest 3650 days. 0 while source_range.pnl_series_status is
    # pending, ...
    pnl_days: int
    # The wallet's sports and esports markets: the rows of the export's markets section, before its 50,000-row
    # cap.
    exported_markets: int
    # Estimated trades in the wallet's sports and esports markets: the summed trade counts of those markets. The
    # file counts its own rows in generation.source_watermarks.trades.rows.
    estimated_trade_rows: int
    # Estimated file size from estimated_trade_rows and exported_markets.
    estimated_size_mb: float


class LargeExportPolicy(TypedDict):
    mode: Literal["v1_async_export"]
    current_internal_route: str
    # Programmatic API-key-gated export routes (submit/status/download/cancel) and supported formats (json,
    # ndjson, csv).
    v1_async: LargeExportPolicyV1Async
    direct_streaming: LargeExportPolicyDirectStreaming
    async_job: LargeExportPolicyAsyncJob
    rate_limit: LargeExportPolicyRateLimit


class LargeExportPolicyV1Async(TypedDict):
    """Programmatic API-key-gated export routes (submit/status/download/cancel) and supported formats
    (json, ndjson, csv)."""
    # POST route template to submit an export job. fresh=true asks for a snapshot read after the submit instead of
    # reusing a finished one.
    submit_route: str
    # GET route template to poll job status.
    status_route: str
    # GET route template that 302-redirects to the file.
    download_route: str
    # POST route template to cancel a queued or running job.
    cancel_route: str
    # Supported ?format= values.
    formats: list[Literal["json", "ndjson", "csv"] | str]
    # Possible job status values.
    status_values: list[Literal["queued", "running", "ready", "failed", "reconcile_required", "expired", "cancel_requested", "cancelled"] | str]
    # How long a finished export is retained before expiry.
    retention: str


class LargeExportPolicyDirectStreaming(TypedDict):
    available_when: str
    backpressure: str
    chunk_size_rows: int


class LargeExportPolicyAsyncJob(TypedDict):
    available_when: str
    status_values: list[str]
    retention: str


class LargeExportPolicyRateLimit(TypedDict):
    daily_cap_per_user: int
    per_address_hourly_cap: int


class TraderExportJob(TypedDict):
    object: Literal["trader_export_job"]
    data: TraderExportJobData
    meta: ResponseMeta


class _TraderExportJobDataRequired(TypedDict):
    # Format: int64.
    job_id: int
    # queued: waiting for a worker. A running job reads queued again, with error saying why, when its worker
    # restarts for a deploy (the next worker claims it within seconds) or stops without handing it back (requeued
    # within a ...
    status: Literal["queued", "running", "ready", "failed", "reconcile_required", "expired", "cancel_requested", "cancelled"] | str
    format: Literal["json", "ndjson", "csv"] | str
    # Trade rows the file holds: trades in the wallet's sports and esports markets, counted in the file's own read
    # snapshot. Null until the worker has read the snapshot (queued, and early in running); a job accepted before
    # ...
    total_trades: int | None
    # Trade rows written so far; equals total_trades once the file is read. Format: int64.
    processed_trades: int | None
    # Format: int64.
    file_size: int | None
    error: str | None
    # True when status never changes again (ready, failed, expired, cancelled). Stop polling.
    terminal: bool
    # What to do next: poll the status route after poll_after_s, follow the download route, or submit a new
    # export. Published beside status so a status value added later does not strand a client.
    next_action: Literal["poll", "download", "resubmit"] | str
    # Format: date-time.
    created_at: str
    # When the worker last claimed the job; null while queued. Format: date-time.
    started_at: str | None
    # When the file became downloadable. null before ready, and on jobs finalized before this field existed.
    # Format: date-time.
    ready_at: str | None
    # Format: date-time.
    failed_at: str | None
    # The retention window: 24 hours from submit. A ready file downloads until this instant; a job that has not
    # reached ready by it fails. A reused job (200 on submit) keeps its original window. Format: date-time.
    expires_at: str
    # When the job became expired; null until then. Format: date-time.
    expired_at: str | None
    # What the file is a snapshot of: the trader's served-data clock (the latest position refresh, else the last
    # completed sync) when the file was written; the same value as export_metadata.data_as_of inside the file.
    # null ...
    data_as_of: str | None
    # When the owner asked to cancel the job; null otherwise. Set on every cancelled job, including one cancelled
    # while queued. While status is cancel_requested this is the instant the worker was asked to stop. Format: ...
    cancel_requested_at: str | None
    # When the job reached cancelled; null until then. Format: date-time.
    cancelled_at: str | None
    # Worker claims so far. A claim handed back when its worker restarts for a deploy is not counted, so attempt
    # steps back by one when the job reads queued again for that reason.
    attempt: int
    # The job fails when attempt reaches this.
    max_attempts: int


class TraderExportJobData(_TraderExportJobDataRequired, total=False):
    # Seconds to wait before polling again. Absent when terminal. 5 while queued, running or cancel_requested; 300
    # while reconcile_required, the cadence that state can change at.
    poll_after_s: int
    # Present only while status is ready: the stored object's identity, so a client can check the download it
    # receives.
    artifact: TraderExportJobDataArtifact


class TraderExportJobDataArtifact(TypedDict):
    """Present only while status is ready: the stored object's identity, so a client can check the download
    it receives."""
    # Stable identity for this completed export artifact; unchanged when a temporary download URL is renewed.
    artifact_id: str
    # The storage ETag of the object.
    etag: str | None
    # Bytes on the wire (gzip); file_size is the decompressed size. Format: int64.
    compressed_size_bytes: int | None
    content_type: Literal["application/json", "application/x-ndjson", "text/csv"] | str
    content_encoding: Literal["gzip"]
    # Immutable manifest for artifacts generated with manifest support; null on historical artifacts written
    # before this contract.
    manifest: TraderExportArtifactManifest | None


class TraderExportArtifactManifest(TypedDict):
    # Version of the artifact manifest contract.
    manifest_version: str
    # Serialization used for the decompressed content.
    format: Literal["json", "ndjson", "csv"] | str
    # Stable schema identifier for the selected serialization.
    schema_version: Literal["trader-export-json-v1", "trader-export-ndjson-v1", "trader-export-csv-v1"] | str
    # Sections represented by the artifact. JSON and NDJSON carry the full envelope and trades; CSV carries trade
    # rows only.
    coverage: Literal["full_envelope_and_trades", "trades_only"] | str
    generation: TraderExportGeneration
    # Number of trade rows written. Format: int64.
    row_count: int
    # Exact byte count of the decompressed content stream clients receive. Format: int64.
    content_size_bytes: int
    # Lowercase SHA-256 of the decompressed content bytes.
    content_sha256: str
    # Exact byte count of the gzip-compressed bytes stored by the object provider. Format: int64.
    compressed_size_bytes: int
    # Lowercase SHA-256 of the stored gzip bytes; the multipart ETag is not used as this checksum.
    compressed_sha256: str


class _TraderExportGenerationRequired(TypedDict):
    # Opaque generation identity selected for the coherent read snapshot. Format: uuid.
    id: str
    # Format: date-time.
    selected_at: str
    consistency: Literal["repeatable_read"]
    source_watermarks: TraderExportSourceWatermarks


class TraderExportGeneration(_TraderExportGenerationRequired, total=False):
    # The markets the file's trades and markets sections hold: sports and esports markets only
    # (export_metadata.scope_note in a JSON or NDJSON file names the sections that still cover every market).
    # Absent on a file written ...
    product_scope: Literal["sports_esports_v1"]


class TraderExportSourceWatermarks(TypedDict):
    positions: TraderExportPositionWatermark
    pnl: TraderExportPnlWatermark
    categories: TraderExportCategoryWatermark
    trades: TraderExportTradeWatermark


class TraderExportPositionWatermark(TypedDict):
    source: str
    coverage: str
    # Format: int64.
    generation: int | None
    # Format: date-time.
    data_as_of: str | None


class TraderExportPnlWatermark(TypedDict):
    source: str
    coverage: str
    # Format: int64.
    revision: int | None
    # Format: date-time.
    observed_at: str | None


class TraderExportCategoryWatermark(TypedDict):
    source: str
    coverage: str
    # Format: date-time.
    publication_fence: str | None
    # Format: date-time.
    data_as_of: str | None


class TraderExportTradeWatermark(TypedDict):
    source: str
    # sports_esports_rows: the file holds every stored trade in the wallet's sports and esports markets.
    # all_matching_rows on a file written before 2026-10-22, which holds every market's trades.
    coverage: str
    # Trade rows the file holds, counted in the same read snapshot as the rows. Format: int64.
    rows: int
    # Format: date.
    first_activity_date: str | None


class Usage(TypedDict):
    object: Literal["usage"]
    data: UsageData
    meta: ResponseMeta


class UsageData(TypedDict):
    rate_limit: UsageDataRateLimit
    # UTC-day usage count. Current V1 has no daily hard cap, so limit and remaining are null rather than
    # synthesized.
    daily_usage: UsageDataDailyUsage
    # The monthly request quota (#16111): where the account stands against the requests the current Pro or Max
    # plan includes per UTC calendar month. Reading it here spends nothing. null only when the month's count could
    # not ...
    monthly_quota: UsageDataMonthlyQuota | None


class UsageDataRateLimit(TypedDict):
    used: int
    # The per-minute window's limit for the caller's plan: 100 requests on Pro, 400 on Max. The same number
    # RateLimit-Limit reports on a counted request.
    limit: int
    remaining: int
    reset_at: int
    window_seconds: int


class UsageDataDailyUsage(TypedDict):
    """UTC-day usage count. Current V1 has no daily hard cap, so limit and remaining are null rather than
    synthesized."""
    used: int
    limit: int | None
    remaining: int | None
    reset_at: int
    window_seconds: int


class UsageDataMonthlyQuota(TypedDict):
    """The monthly request quota (#16111): where the account stands against the requests the current Pro or
    Max plan includes per UTC calendar month. Reading it here spends nothing. null only when the month's
    count could not be read for this response."""
    # Requests this UTC calendar month that answered below 500. A 4xx counts. A 5xx does not.
    used: int
    # Requests the account's plan includes per UTC calendar month: 500,000 for Pro, 2,000,000 for Max.
    limit: int
    remaining: int
    # Unix seconds: the first instant of the next UTC calendar month.
    reset_at: int
    # Unix seconds: from when request limit + 1 is refused for an account the quota binds.
    enforced_from: int
    # Whether requests over this account's ceiling are refused right now: false before enforced_from and for an
    # admin account.
    binding: bool
    # Pay as you go is on: requests over the quota keep answering and bill on a monthly invoice, up to ceiling.
    pay_as_you_go: bool
    # The most requests this account is admitted in a UTC calendar month once enforcement has begun: limit, or
    # four times limit with pay as you go on (2,000,000 for Pro). null for an admin account, which no number
    # stops. ...
    ceiling: int | None
    # Why pay as you go is unavailable, or null. usage_price_reconciliation_required: the account's usage
    # subscription carries a historical price whose included requests differ from its plan's, so pay as you go
    # stays off ...
    unavailable_reason: Literal["usage_price_reconciliation_required", None] | str | None


class AccountIdentity(TypedDict):
    object: Literal["account"]
    data: AccountIdentityData
    meta: ResponseMeta


class AccountIdentityData(TypedDict):
    user_id: int
    credential_id: int
    # The kind of credential that made the request: api_key is a full-access developer key, oauth_grant an OAuth
    # access token, integration_key a named integration key with fixed scopes created on ...
    credential_kind: Literal["api_key", "oauth_grant", "integration_key"] | str
    # The credential is currently valid; revoked, expired or unknown credentials are rejected.
    credential_status: Literal["active"]
    entitlement: AccountIdentityDataEntitlement
    # The plan whose features this credential can use now: pro or max. null whenever paid_data_access is not
    # active. The plan sets the per-minute rate limit and the monthly quota; GET /api/v1/usage reports both with
    # what is ...
    plan: Literal["pro", "max", None] | str | None
    # The scopes an OAuth grant or integration key carries; null for full developer-key access.
    scopes: list[str] | None


class AccountIdentityDataEntitlement(TypedDict):
    # active while a Pro or Max plan admits data routes. payment_overdue while the plan is live but an invoice is
    # unpaid (data routes answer 402 payment_overdue). lapsed once a subscription the account held has ended, and
    # ...
    paid_data_access: Literal["active", "payment_overdue", "lapsed", "never_subscribed"] | str
    # What a person does at https://0xinsider.com/billing to restore paid data access: pay_invoice when
    # payment_overdue, renew_subscription when lapsed, subscribe when never_subscribed; null while
    # paid_data_access is active.
    recovery_action: Literal["pay_invoice", "renew_subscription", "subscribe", None] | str | None


__SubmitWhaleDatasetBodyRequiredFields = TypedDict("__SubmitWhaleDatasetBodyRequiredFields", {
    # Format: date-time.
    "from": "str",
    # Format: date-time.
    "to": "str",
}, total=True)

class _SubmitWhaleDatasetBodyRequired(__SubmitWhaleDatasetBodyRequiredFields):
    pass


class SubmitWhaleDatasetBody(_SubmitWhaleDatasetBodyRequired, total=False):
    # Raw provider condition id or mkt_-prefixed id.
    condition_id: str
    # USD minimum, normalized to cents like replay. Every trade stored from 2026-07-06 is already 10,000 USD or
    # more, so a value under 10000 changes only earlier trades.
    min_size: float


class WhaleDatasetJob(TypedDict):
    object: Literal["whale_dataset_job"]
    data: WhaleDatasetJobData
    meta: ResponseMeta


class _WhaleDatasetJobDataRequired(TypedDict):
    # Format: int64.
    job_id: int
    # queued: waiting for a worker. A running job reads queued again, with error saying why, when its worker
    # restarts for a deploy (the next worker claims it within seconds) or stops without handing it back (requeued
    # within a ...
    status: Literal["queued", "running", "ready", "failed", "reconcile_required", "expired", "cancel_requested", "cancelled"] | str
    format: Literal["ndjson"]
    # Format: int64.
    total_trades: int | None
    # Format: int64.
    processed_trades: int | None
    # Format: int64.
    file_size: int | None
    error: str | None
    # True when status never changes again (ready, failed, expired, cancelled). Stop polling.
    terminal: bool
    # What to do next: poll the status route after poll_after_s, follow the download route, or submit a new
    # export. Published beside status so a status value added later does not strand a client.
    next_action: Literal["poll", "download", "resubmit"] | str
    # Format: date-time.
    created_at: str
    # When the worker last claimed the job; null while queued. Format: date-time.
    started_at: str | None
    # When the file became downloadable. null before ready, and on jobs finalized before this field existed.
    # Format: date-time.
    ready_at: str | None
    # Format: date-time.
    failed_at: str | None
    # The retention window: 24 hours from submit. A ready file downloads until this instant; a job that has not
    # reached ready by it fails. A reused job (200 on submit) keeps its original window. Format: date-time.
    expires_at: str
    # When the job became expired; null until then. Format: date-time.
    expired_at: str | None
    # Snapshot selection clock, null until the artifact is written; not provider completeness. Format: date-time.
    data_as_of: str | None
    # When the owner asked to cancel the job; null otherwise. Set on every cancelled job, including one cancelled
    # while queued. While status is cancel_requested this is the instant the worker was asked to stop. Format: ...
    cancel_requested_at: str | None
    # When the job reached cancelled; null until then. Format: date-time.
    cancelled_at: str | None
    # Worker claims so far. A claim handed back when its worker restarts for a deploy is not counted, so attempt
    # steps back by one when the job reads queued again for that reason.
    attempt: int
    # The job fails when attempt reaches this.
    max_attempts: int
    filters: WhaleDatasetFilters


class WhaleDatasetJobData(_WhaleDatasetJobDataRequired, total=False):
    # Seconds to wait before polling again. Absent when terminal. 5 while queued, running or cancel_requested; 300
    # while reconcile_required, the cadence that state can change at.
    poll_after_s: int
    # Present only while status is ready: the stored object's identity, so a client can check the download it
    # receives.
    artifact: WhaleDatasetJobDataArtifact


class WhaleDatasetJobDataArtifact(TypedDict):
    """Present only while status is ready: the stored object's identity, so a client can check the download
    it receives."""
    # Stable identity for this completed export artifact; unchanged when a temporary download URL is renewed.
    artifact_id: str
    # The storage ETag of the object.
    etag: str | None
    # Bytes on the wire (gzip); file_size is the decompressed size. Format: int64.
    compressed_size_bytes: int | None
    content_type: Literal["application/x-ndjson"]
    content_encoding: Literal["gzip"]
    # Immutable source, window, replay handoff, count and hashes of both content and gzip bytes.
    manifest: WhaleDatasetArtifactManifest | None


class WhaleDatasetArtifactManifest(TypedDict):
    # Version of the artifact manifest contract.
    manifest_version: str
    format: Literal["ndjson"]
    schema_version: Literal["whale_dataset_v1"]
    coverage: Literal["best_effort_detected_whale_alerts"]
    generation: WhaleDatasetGeneration
    # Number of trade rows written. Format: int64.
    row_count: int
    # Exact byte count of the decompressed content stream clients receive. Format: int64.
    content_size_bytes: int
    # Lowercase SHA-256 of the decompressed content bytes.
    content_sha256: str
    # Exact byte count of the gzip-compressed bytes stored by the object provider. Format: int64.
    compressed_size_bytes: int
    # Lowercase SHA-256 of the stored gzip bytes; the multipart ETag is not used as this checksum.
    compressed_sha256: str


class WhaleDatasetGeneration(TypedDict):
    dataset_schema_version: Literal["whale_dataset_v1"]
    # Format: uuid.
    id: str
    # Format: date-time.
    selected_at: str
    consistency: Literal["repeatable_read_commit_horizon"]
    filters: WhaleDatasetFilters
    # All snapshot rows have a writer xid strictly below this closed visibility horizon. Decimal string preserves
    # integer precision.
    commit_horizon_xid: str
    continuation: WhaleDatasetContinuation
    source: Literal["whale_alerts"]
    # Best-effort detected whale alerts only; not all provider fills. No trader or market enrichment.
    coverage: str
    # Format: date-time.
    expires_at: str
    extraction_elapsed_ms: int


_WhaleDatasetFiltersFields = TypedDict("_WhaleDatasetFiltersFields", {
    # Format: date-time.
    "from": "str",
    # Format: date-time.
    "to": "str",
    "condition_id": "str | None",
    "min_size_cents": "int | None",
}, total=True)

class WhaleDatasetFilters(_WhaleDatasetFiltersFields):
    """Normalized immutable request; [from, to), maximum 31 days; min_size rounded to cents like durable
    replay."""


class WhaleDatasetContinuation(TypedDict):
    path: Literal["/api/v1/events/feed/since"]
    # Opaque commit-safe replay cursor; replay the same condition_id and min_size.
    cursor: str
    # Writer floor included by the replay cursor. It can precede the snapshot horizon to include arrivals after
    # the finite window end.
    from_commit_xid: str
    condition_id: str | None
    # Normalized USD threshold; pass it to the replay query.
    min_size: str | None
    deduplication_identity: str
    time_window_applies_to_deltas: Literal[False]
    delivery: str


class GetPickOfTheDayLedgerEntryResponse(TypedDict):
    object: Literal["pick_of_the_day_ledger_entry"]
    data: PickOfTheDayLedgerEntry
    meta: ResponseMeta


class GetPickOfTheDayWalletMarketsResponse(TypedDict):
    object: Literal["pick_of_the_day_wallet_markets"]
    data: GetPickOfTheDayWalletMarketsResponseData
    meta: ResponseMeta


class GetPickOfTheDayWalletMarketsResponseData(TypedDict):
    address: str
    # Format: date-time.
    as_of: str
    basis: Literal["at_release", "current"] | str
    category: str
    has_more: bool
    listed: GetPickOfTheDayWalletMarketsResponseDataListed1 | GetPickOfTheDayWalletMarketsResponseDataListed2 | GetPickOfTheDayWalletMarketsResponseDataListed3
    markets: list[GetPickOfTheDayWalletMarketsResponseDataMarketsItem]
    name: str | None
    next_cursor: str | None
    pick_id: int
    printed: GetPickOfTheDayWalletMarketsResponseDataPrinted1 | None
    sample: Literal["edge", "record"] | str
    scope: str | None
    within: Literal["scope", "category"] | str


class GetPickOfTheDayWalletMarketsResponseDataListed1(TypedDict):
    markets: int
    matches_printed: bool | None
    status: Literal["counted"]
    won: float
    won_share: float | None


class GetPickOfTheDayWalletMarketsResponseDataListed2(TypedDict):
    status: Literal["counting"]


class GetPickOfTheDayWalletMarketsResponseDataListed3(TypedDict):
    status: Literal["unavailable"]


class _GetPickOfTheDayWalletMarketsResponseDataMarketsItemRequired(TypedDict):
    condition_id: str
    polymarket_url: str | None
    price_paid: float | None
    realized_pnl_usd: float | None
    result: Literal["won", "lost", "split", "profit", "loss"] | str
    # Format: date-time.
    settled_at: str | None
    side: Literal["yes", "no", "both"] | str | None
    side_name: str | None
    stake_usd: float | None
    title: str | None
    won_share: float


class GetPickOfTheDayWalletMarketsResponseDataMarketsItem(_GetPickOfTheDayWalletMarketsResponseDataMarketsItemRequired, total=False):
    # When the wallet last traded in this market (the page order key, newest first). settled_at can be later when
    # the market resolved after the wallet's last trade. Format: date-time.
    last_trade_at: str


class GetPickOfTheDayWalletMarketsResponseDataPrinted1(TypedDict):
    markets: int
    won: float
    won_share: float | None


class CreateWebhookVerificationAttemptRequest(TypedDict):
    # The original one-time token returned by webhook creation or a URL change. Sent only in the request body and
    # signed receiver challenge.
    verification_token: str


class CreateWebhookVerificationAttemptResponse(TypedDict):
    object: Literal["webhook_verification_attempt"]
    data: WebhookVerificationAttempt
    meta: ResponseMeta


class WebhookVerificationAttempt(TypedDict):
    # Format: uuid.
    id: str
    object: Literal["webhook_verification_attempt"]
    # Format: int64.
    webhook_id: int
    # queued/running are pending consent. verified means the same endpoint revision answered 2xx and activated
    # atomically. failed/cancelled/expired are terminal and do not restart on polling or replay.
    state: Literal["queued", "running", "verified", "failed", "cancelled", "expired"] | str
    # Sanitized last observation. Null before an observation; queued retries may retain their previous failure
    # outcome.
    outcome: Literal["verified", "target_rejected", "challenge_timeout", "transport_failed", "receiver_rejected", "token_expired", "endpoint_changed", "owner_revoked", "attempts_exhausted", "internal_error", None] | str | None
    attempt_count: int
    max_attempts: Literal[4]
    # Earlier of the verification-token deadline and 15 minutes after admission. Activation is forbidden at or
    # after this instant. Format: date-time.
    expires_at: str
    # Scheduled retry/admission time while queued; null while running or terminal. Format: date-time.
    next_attempt_at: str | None
    # Actual receiver HTTP status, when one arrived. No receiver response body or resolved address is returned.
    last_response_status: int | None
    # Format: date-time.
    started_at: str | None
    # Format: date-time.
    completed_at: str | None
    # Format: date-time.
    created_at: str
    # Format: date-time.
    updated_at: str
    # Relative authorized API path for this attempt. Uses the same bearer credential as admission.
    status_url: str


class _ComboFillsResponseRequired(TypedDict):
    object: Literal["list"]
    data: list[ComboFill]
    sort: Literal["recent", "largest", "payout"] | str
    window: Literal["24h", "7d", "all"] | str
    # Format: int64.
    limit: int
    coverage: ComboCoverage
    # A continuation is available based on page fullness. Its next page may be empty.
    has_more: bool
    meta: ResponseMeta


class ComboFillsResponse(_ComboFillsResponseRequired, total=False):
    # Exclusive block_number:log_index continuation for recent ordering.
    next_cursor: str
    # Continuation offset for largest or payout ordering. Format: int64.
    next_offset: int


class ComboFill(TypedDict):
    # Stable fill identity.
    id: str
    # Format: int64.
    block_number: int
    # Format: int64.
    log_index: int
    # Format: date-time.
    block_timestamp: str
    tx_hash: str
    # Taker wallet address.
    trader: str | None
    trader_name: str | None
    trader_grade: Literal["S", "A", "B", "C", "D", "F", None] | str | None
    # The wallet's newest known trade: the later of its recorded wallet-wide trade time and this fill's
    # block_timestamp. Since 2026-11-20 (#36342) it is never earlier than the fill and is set for a wallet with no
    # recorded ...
    last_traded_at: str | None
    action: Literal["buy", "sell"] | str
    # Combo identifier: 0x followed by 62 lowercase hex characters. This differs from a binary market condition
    # ID.
    condition_id: str
    # 0 is YES, 1 is NO. Format: int64.
    outcome_index: int
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    shares: str
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    collateral_usdc: str
    # Execution price for the traded outcome; null for a zero-share event.
    price: str | None
    # Execution price normalized to YES.
    price_yes: str | None
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    fee_usdc: str
    # Format: int64.
    leg_count: int | None
    # Result of the YES conjunction, independent of the wallet side or its P&L.
    status: Literal["pending", "won", "lost", "unknown"] | str
    status_reason: str | None
    # Format: int64.
    won_legs: int
    # Shares per dollar at execution; not a forecast or guaranteed return.
    payout_multiplier: str | None
    legs: list[ComboLeg]


class ComboLeg(TypedDict):
    # Format: int64.
    leg_index: int
    # Format: int64.
    outcome_index: int
    # Format: int64.
    module_id: int
    state: Literal["pending", "won", "lost", "void", "unknown"] | str
    market: ComboLegMarket | None


class _ComboLegMarketRequired(TypedDict):
    # Source of the leg facts.
    source: Literal["markets", "provider"] | str
    # Full binary CTF condition ID for this leg.
    condition_id: str
    title: str | None
    slug: str | None
    event_slug: str | None
    # Backed outcome label (team name, Over/Under, or Yes/No); null when direction is NEUTRAL (#39538).
    outcome_label: str | None
    image: str | None
    category: str | None
    # Provider outcome index; negative sentinels describe void or unresolved states. Format: int64.
    winning_outcome: int | None
    # Format: date-time.
    resolved_at: str | None
    # A closed market may still have no terminal outcome.
    market_closed: bool | None
    # Stored daily price for this leg outcome token; not a live quote.
    pick_price_daily: float | None
    # Observation time of the stored daily price. Format: date-time.
    pick_price_as_of: str | None
    # Whole days since the stored daily bucket. Format: int64.
    pick_price_age_days: int | None
    # Unmodified provider leg status when available.
    provider_leg_status: str | None
    # Kickoff stored on the local market, in UTC. Null when the leg has no local market or the market has no
    # kickoff. Format: date-time.
    game_start_time: str | None
    # True only when that kickoff's calendar date is before today in UTC. False on the kickoff's own date and
    # false when there is no kickoff. True does not mean the game is over: a game that kicks off late in the UTC
    # day is ...
    kickoff_date_passed: bool
    # Whether the game this market belongs to has ended, from the same stored game state GET
    # /api/v1/games/{event_slug} reads. A market in a child event, such as a soccer game's more-markets event,
    # reads its parent game. ...
    game_ended: bool | None
    # The day the game is played, as its event page names it. The event slug's date while that date holds the
    # kickoff in some time zone from UTC-12 to UTC+14, so an evening game west of UTC that starts after midnight
    # UTC ...
    game_day: str | None


class ComboLegMarket(_ComboLegMarketRequired, total=False):
    # The leg's event on Polymarket, carrying the 0xinsider tags:
    # `https://polymarket.com/event/<event_slug>?via=0xinsider&r=0xinsidercom`. Present whenever `event_slug` is.
    # Format: uri.
    polymarket_url: str


class ComboCoverage(TypedDict):
    state: Literal["paused", "uninitialized", "stale", "backfilling", "live"] | str
    ingest_enabled: bool
    cursors: list[ComboCoverageCursor]
    # Format: int64.
    max_lag_blocks: int | None
    # Format: date-time.
    oldest_cursor_update: str | None
    # Format: int64.
    lifecycle_lag_blocks: int | None
    lifecycle_backfilling: bool
    # Time the coverage state was evaluated; not a market-price timestamp. Format: date-time.
    computed_at: str


class ComboCoverageCursor(TypedDict):
    # Indexed contract.
    contract: str
    # Format: int64.
    last_block: int
    # Format: int64.
    seed_block: int
    seed_origin: str
    # Format: int64.
    chain_finalized_block: int | None
    # Format: int64.
    lag_blocks: int | None
    # Format: date-time.
    updated_at: str


class CombosSummaryResponse(TypedDict):
    object: Literal["combos_summary"]
    data: CombosSummary
    meta: ResponseMeta


class CombosSummary(TypedDict):
    """Stored live combo count. Null means the first count is unavailable, never zero."""
    live: ComboLiveCount | None


class ComboLiveCount(TypedDict):
    # Traded combos whose YES conjunction remains pending. Format: int64.
    count: int
    # Time the count was computed; check its age before using it. Format: date-time.
    computed_at: str


class ComboResponse(TypedDict):
    object: Literal["combo"]
    data: ComboDetail
    meta: ResponseMeta


class ComboDetail(TypedDict):
    """One combo with its newest 100 fills and all-time lifecycle totals. Paid API callers receive full
    access."""
    access: Literal["full"]
    combo: Combo
    fills: list[ComboFill]
    lifecycle: ComboLifecycleStats | None
    coverage: ComboCoverage


class Combo(TypedDict):
    # Combo identifier: 0x followed by 62 lowercase hex characters. This differs from a binary market condition
    # ID.
    condition_id: str
    # Format: int64.
    leg_count: int | None
    # Format: date-time.
    prepared_at: str | None
    # Whether the preparation event has been indexed.
    legs_known: bool
    legs: list[ComboLeg]
    window: ComboWindowStats | None
    totals: ComboTotals | None
    # Result of the YES conjunction, independent of the wallet side or its P&L.
    status: Literal["pending", "won", "lost", "unknown"] | str
    # Reason the conjunction result cannot be verified, when unknown.
    status_reason: str | None


class ComboWindowStats(TypedDict):
    # Format: int64.
    fills: int
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    volume_usdc: str
    # Format: int64.
    distinct_traders: int
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    largest_fill_usdc: str


class ComboTotals(TypedDict):
    # Format: int64.
    fills: int
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    volume_usdc: str
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    largest_fill_usdc: str
    # Format: date-time.
    first_fill_at: str
    # Format: date-time.
    last_fill_at: str
    # Last taker execution normalized to YES; not a current quote.
    last_fill_price_yes: str | None
    # Format: int64.
    last_fill_outcome_index: int
    last_fill_action: Literal["buy", "sell"] | str


class ComboLifecycleStats(TypedDict):
    # Format: int64.
    splits: int
    # Format: int64.
    merges: int
    # Format: int64.
    redeems: int
    # Format: int64.
    compresses: int
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    split_usdc: str
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    merge_usdc: str
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    redeemed_shares: str
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    redeemed_usdc: str
    # Exact decimal string from the stored chain or SQL value; preserve precision until display.
    compressed_usdc: str
    # Format: date-time.
    last_event_at: str


class _EdgeHunterBoardResponseRequired(TypedDict):
    object: Literal["edge_hunter"]
    data: EdgeHunterBoard
    meta: ResponseMeta


class EdgeHunterBoardResponse(_EdgeHunterBoardResponseRequired, total=False):
    # Normalized axes requested with a selector or category; omitted on an unselected default read.
    selection: EdgeHunterSelection


class EdgeHunterBoard(TypedDict):
    """The full Max-only Edge Hunter board. Defaults cover all sports and esports with B grade floor,
    48-hour horizon and at most 30 rows; common selections, legacy category, min_grade and limit narrow
    that projection. No pagination or ETag. Rows add frozen market_context discovery metadata."""
    # When the ranked snapshot was computed. Date current quotes with their own ts values. Format: date-time.
    as_of: str
    horizon_hours: int
    # Effective holder-presence grade floor, S or A (default A; B requests normalize to A since every ranked row
    # requires S or A money). A holder at that grade or better admits the row; other holders remain visible.
    min_grade: Literal["S", "A", "B"] | str
    # live uses the current graded holder pile; db_only is a weaker stored-data fallback.
    ranking_source: Literal["live", "db_only"] | str
    # degraded means directional enrichment was unavailable.
    directional_source: Literal["live", "degraded"] | str
    cached_age_seconds: int | None
    viewer: Literal["max"]
    # Always null: Edge Hunter has no free signal slot.
    free_rank: int | None
    # Ranked rows after normalized selections and grade filtering, before the view-specific limit cap.
    total: int
    rows: list[EdgeHunterRow]
    # Markets the window and selection evaluated without a row, by reason. Candidates enter from 24-hour S/A/B
    # large trades or multi-wallet S/A positioning, so total plus the four counts covers the evaluated candidates
    # (with ...
    unranked: EdgeHunterBoardUnranked1 | None


class EdgeHunterRow(TypedDict):
    """One full Max row from Edge Hunter. signal is populated on every row this endpoint returns. Identity
    and quotes preserve provider values; unknown values stay null."""
    rank: int
    state: Literal["full"]
    free: Literal[False]
    condition_id: str
    event_slug: str | None
    title: str | None
    category: Literal["Basketball", "Football", "Baseball", "Hockey", "MMA", "Boxing", "Soccer", "Cricket", "Golf", "Tennis", "Esports", "Racing", "Table Tennis", "Pickleball", "Sports", None] | str | None
    raw_category: str | None
    # Format: date-time.
    game_start_time: str | None
    # Cumulative provider taker volume in shares, not cash in USD. Null when unavailable.
    volume: float | None
    participants: list[EdgeHunterParticipant]
    image: str | None
    outcomes: list[EdgeHunterOutcome]
    signal: EdgeHunterSignal | None
    # Required nullable frozen metadata context. Null only during the legacy-generation transition; selected reads
    # require sidecar readiness and fail closed with 503 instead.
    market_context: EdgeHunterMarketContext | None
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # every ...
    protocol_version: Literal["v1", "v2"] | str


class _EdgeHunterParticipantRequired(TypedDict):
    name: str


class EdgeHunterParticipant(_EdgeHunterParticipantRequired, total=False):
    # Format: int64.
    provider_id: int
    logo: str
    logo_mark_dark: bool
    color: str
    headshot: str
    # Format: int64.
    headshot_revision: int
    tour: str
    logo_mark_light: bool
    logo_mark_measured: bool


class EdgeHunterOutcome(TypedDict):
    """One provider outcome in fixed YES/NO order, including its frozen token identity and independently
    observed quote. Null current_price means no verified current quote is available."""
    index: Literal[0, 1] | int
    label: str | None
    # Format: int64.
    provider_id: int | None
    # Frozen provider CLOB token ID for this exact outcome in YES/NO order. Null when unavailable; not a
    # participant identity.
    token_id: str | None
    current_price: EdgeHunterPrice | None


class _EdgeHunterPriceRequired(TypedDict):
    # Provider probability as a decimal string. Keep its precision until display.
    price: str
    basis: Literal["midpoint", "last_trade"] | str
    # Source observation clock in epoch milliseconds, represented as a string.
    ts: str


class EdgeHunterPrice(_EdgeHunterPriceRequired, total=False):
    # Backend validation clock in epoch milliseconds. Omitted when no current-source validation is available.
    validated_at: str


class EdgeHunterSignal(TypedDict):
    """Backed-side analytics, token identity, frozen ranked_at and aggregate category evidence from the
    ranked snapshot, plus a separately dated current quote. Scores rank attention; they are not
    probabilities or order instructions."""
    piled_side: str | None
    piled_outcome_index: Literal[0, 1] | int
    # Fraction of graded money on the backed side, not a percentage from 0 to 100.
    sharp_pct: float | None
    backed_sharp_usd: float
    s_count: int
    a_count: int
    b_count: int
    graded_holders: int
    top_grade: Literal["S", "A", "B", None] | str | None
    smart_score: float | None
    net_side: str | None
    conviction_score: float
    one_way_holder_count: int | None
    hedged_holder_count: int | None
    one_way_graded_usd: float | None
    directional_confidence: float | None
    directional_rank_score: float
    current_price: EdgeHunterPrice | None
    # Frozen provider CLOB token ID for the backed outcome. Null when unavailable; matches
    # outcomes[piled_outcome_index].token_id when the shared provider context is available.
    token_id: str | None
    # UTC computation time copied from this ranked row's frozen signal_created_at. It dates the ranking, not the
    # separately observed quote, metadata writer, or wallet entry. Format: date-time.
    ranked_at: str
    # Existing aggregate category evidence copied from the same ranked snapshot. Read its status, coverage and own
    # clocks; it never changes admission or ordering and is not a predicted return.
    category_skill: EdgeHunterCategorySkill
    # Backed-side A-grade wallets holding at least $25 net value at snapshot time.
    counted_a_count: int
    # Backed-side S-grade wallets holding at least $25 net value at snapshot time.
    counted_s_count: int
    # Normalized implied probability (0..1) of the backed outcome at snapshot time, computed from the Yes/No
    # midpoint pair.
    implied_price_share: float | None
    # Opposing-outcome S and A wallets holding at least $25 net value at snapshot time.
    opposing_sa_count: int
    # S and A money share minus implied_price_share on the backed outcome (>= 0.05 on ranked signals).
    price_divergence: float | None


class EdgeHunterCategorySkill(TypedDict):
    """Category evidence over the full uncapped piled-side S and A holder allocation. It never changes
    signal membership, ordering, routing, or sizing."""
    status: Literal["live", "insufficient", "stale", "unknown", "degraded"] | str
    model_version: str
    taxonomy_version: str | None
    platform: Literal["polymarket"]
    scope: Literal["observed_goldsky_primary_taker_fill"]
    source_coverage: Literal["partial_whale_threshold_fills", "graded_wallet_fills"] | str
    # Format: date-time.
    observation_started_at: str
    # Format: date-time.
    as_of: str
    canonical_category: str | None
    eligible_holders: int
    covered_holders: int
    backed_sharp_usd: float | None
    covered_backed_usd: float | None
    coverage_pct: float | None
    weighted_edge_mean: float | None
    weighted_holder_lower_mean: float | None
    specialist_backed_usd: float | None
    specialist_backed_usd_pct: float | None
    largest_holder_backed_usd_pct: float | None
    minimum_holder_event_count: int | None


class EdgeHunterMarketContext(TypedDict):
    """Metadata frozen with the read generation. Values are nullable when the provider/canonical source has
    no value; no title-based inference or current-clock fallback."""
    # Normalized machine/provider league identity. Known wire/tag aliases normalize; other provider identities
    # match exact lowercase keys.
    league: str | None
    # Exact provider series slug, usable in series_slugs selection.
    series_slug: str | None
    # Exact provider sports_market_type, usable in market_types selection.
    market_type: str | None
    # Exact local canonical metadata writer market_canonical.updated_at. This is not a provider observation clock;
    # null means unavailable. Format: date-time.
    metadata_updated_at: str | None


class EdgeHunterBoardUnranked1(TypedDict):
    # A side is backed, but no wallet on it holding at least $25 net value is at or above min_grade.
    below_grade_floor: int
    # No S or A wallet holds either side now; a market only B wallets hold counts here.
    no_graded_holders: int
    # Graded money on the two sides is too evenly split to back a side, and neither side's S and A money share
    # sits at least 0.05 above its market price.
    split_holder_pile: int
    # S or A wallets hold a side, but its money share does not sit far enough above the market price (or lost
    # conflict reconciliation within its game: the other team, the draw, a fade of the backed team, or the other
    # side of ...
    below_price_edge: int


class EdgeHunterSelection(TypedDict, total=False):
    """Normalized requested selection axes. Only requested axes appear; omitted for unselected defaults.
    Arrays are nonempty, sorted and deduplicated. OR within an axis, AND across axes."""
    kind: Literal["sports", "esports"] | str
    # Resolved legacy canonical bucket or non_sport for an unmappable category.
    category: str
    # Canonical sport buckets (including Esports, Table Tennis, and the Sports umbrella) and covered umbrella
    # sports (Rugby, Darts, Volleyball, Handball, Power Slap, Lacrosse, AFL, AFLW), matched case-insensitively
    # with - and ...
    sports: list[str]
    # Normalized machine/provider league identities, such as nfl, cfb, nba, epl, cs2, lol, dota2 or valorant.
    # Known wire/tag aliases normalize; other provider keys match exact lowercase identity. This is separate from
    # ...
    leagues: list[str]
    # Exact provider sports_market_type values. This is an open provider taxonomy, distinct from exact market IDs.
    # Read market_context.market_type; missing selected metadata excludes the row.
    market_types: list[str]
    # Exact market selections. Raw provider condition IDs and the existing mkt_-prefixed aliases normalize to raw
    # IDs. Unknown well-formed IDs return an empty result.
    condition_ids: list[str]
    # Exact provider event slugs. Use event_slug returned on the row; no title or slug-prefix guessing.
    event_slugs: list[str]
    # Exact provider series slugs. Read market_context.series_slug; a missing selected series excludes the row.
    series_slugs: list[str]


class _EdgeHunterSignalsResponseRequired(TypedDict):
    object: Literal["list"]
    view: Literal["signals"]
    data: list[EdgeHunterRankedSignal]
    has_more: bool
    meta: EdgeHunterSignalsResponseMeta


class EdgeHunterSignalsResponse(_EdgeHunterSignalsResponseRequired, total=False):
    """Full Edge Hunter signals list envelope. The view literal distinguishes advanced collections,
    including empty pages."""
    next_cursor: str
    total: int
    # Normalized axes requested with a selector or category; omitted on an unselected default read.
    selection: EdgeHunterSelection


class EdgeHunterRankedSignal(TypedDict):
    """One ranked pre-game sports market where graded sharp money is piled on one side, with required-
    status category evidence from partial forward-observed Polymarket fills."""
    # The side profitable wallets hold, as a provider-backed display label. Canonical spelling of piled_side
    # (#16310), same value: when provider group context is unavailable it may remain a bare Yes/No/Over/Under, so
    # do not ...
    side: str | None
    # UTC time at which the snapshot that ranked this row was computed. Canonical spelling of signal_created_at
    # (#16310), same value. Format: date-time.
    ranked_at: str
    # Recorded side backing score; higher values indicate stronger backing. It counts the piled side's S and A
    # wallets and their share of S and A money; B wallets appear in b_count but are not counted.
    backing_score: float
    # Signed share of graded money on the side, (yes_usd - no_usd)/(yes_usd + no_usd) in [-1, 1] (side-yes
    # positive, side-no negative). Canonical spelling of smart_score (#16309, #16310), same value.
    side_share: float | None
    # Polymarket condition id.
    condition_id: str
    # UTC time at which the immutable signal snapshot was computed. Every row from one snapshot shares this value;
    # it is not provider market creation time and is not rewritten at request time. Deprecated (#16310):
    # `ranked_at` ...
    signal_created_at: str
    # Polymarket CLOB token id (ERC1155 asset id, decimal string) for the PILED outcome; null when unavailable.
    token_id: str | None
    # Canonical sport bucket (e.g. Basketball, Tennis); null when the raw category has no canonical mapping.
    category: Literal["Basketball", "Football", "Baseball", "Hockey", "MMA", "Boxing", "Soccer", "Cricket", "Golf", "Tennis", "Esports", "Racing", "Table Tennis", "Pickleball", "Sports", None] | str | None
    # Raw provider category as stored (e.g. NBA, EPL).
    raw_category: str | None
    title: str | None
    event_slug: str | None
    # Kickoff (UTC). In the future at SNAPSHOT time and within the requested horizon; because the response is
    # served from a shared snapshot cached up to the ~180s TTL, a served kickoff can be up to ~180s in the past
    # relative ...
    game_start_time: str | None
    # Nullable provider-backed piled-outcome display label. When provider group context is unavailable, it may
    # remain a bare Yes/No/Over/Under; do not use it alone as participant identity. Deprecated (#16310): `side` is
    # the ...
    piled_side: str | None
    # Provider binary-column selector: 0 selects outcome_yes/token_id_yes; 1 selects outcome_no/token_id_no. It
    # does not identify home/away or a participant. Use piled_side together with title/event context for display.
    piled_outcome_index: int
    # Piled-side dollar concentration backed_usd / (yes_usd + no_usd), in (0.5, 1] for a real pile; null when
    # there is no sharp USD.
    sharp_pct: float | None
    # Raw piled-side sharp-money USD.
    backed_sharp_usd: float
    # S-grade graded holders on the piled side.
    s_count: int
    # A-grade graded holders on the piled side.
    a_count: int
    # B-grade graded holders on the piled side. Listed, not counted in conviction_score or rank.
    b_count: int
    # Piled-side S and A wallets holding at least $25 net value (s_count + a_count). B wallets are listed in
    # b_count and not counted; before late November 2026 this count added b_count.
    graded_holders: int
    # Best grade among the piled side's counted S and A wallets; null when none. Never B.
    top_grade: Literal["S", "A", "B", None] | str | None
    # Canonical sharp-money score (yes_usd - no_usd)/(yes_usd + no_usd) in [-1, 1] (piled-yes positive, piled-no
    # negative). Deprecated (#16310): `side_share` is the canonical spelling and carries the same value; this key
    # ...
    smart_score: float | None
    # Cumulative provider taker volume in shares, not cash or dollars.
    volume: float | None
    # Aggregate recent flow direction on the market; null when unavailable.
    net_side: Literal["BUY", "SELL", None] | str | None
    # Recorded conviction score; higher values indicate stronger conviction. It counts the piled side's S and A
    # wallets and their share of S and A money; B wallets appear in b_count but are not counted.
    conviction_score: float
    # Piled-side graded holders read one-way: their fresh open legs across the signal game's markets (cross-market
    # within the one game; moneyline+spread family only) all back the same team, or, when the market's holder scan
    # ...
    one_way_holder_count: int | None
    # Piled-side graded holders classified HEDGED across the game by fresh legs (they back two or more distinct
    # teams). A wallet long both outcomes of this market is not one-way and not counted here. Null when the
    # directional ...
    hedged_holder_count: int | None
    # Piled-side graded USD held by one-way wallets (share-weighted allocation of backed_sharp_usd). Null when the
    # directional read was not computed or classified nobody.
    one_way_graded_usd: float | None
    # One-way fraction, in [0, 1], of the piled graded dollars the directional read classified: hedged and two-
    # sided dollars count against it, unclassified ones are left out. Null when the read was not computed or over
    # 10% of ...
    directional_confidence: float | None
    # Recorded side ordering score; higher values sort first. Like conviction_score, it counts S and A wallets,
    # not B wallets.
    directional_rank_score: float
    category_skill: EdgeHunterCategorySkill
    # 1-based rank within the (min_grade-filtered) ranked result.
    rank: int
    # Required nullable frozen metadata context. Null only during the legacy-generation transition; selected reads
    # require sidecar readiness and fail closed with 503 instead.
    market_context: EdgeHunterMarketContext | None
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # every ...
    protocol_version: Literal["v1", "v2"] | str
    # Backed-side A-grade wallets holding at least $25 net value at snapshot time.
    counted_a_count: int
    # Backed-side S-grade wallets holding at least $25 net value at snapshot time.
    counted_s_count: int
    # Normalized implied probability (0..1) of the backed outcome at snapshot time, computed from the Yes/No
    # midpoint pair.
    implied_price_share: float | None
    # Opposing-outcome S and A wallets holding at least $25 net value at snapshot time.
    opposing_sa_count: int
    # S and A money share minus implied_price_share on the backed outcome (>= 0.05 on ranked signals).
    price_divergence: float | None


class _EdgeHunterSignalsResponseMetaRequired(TypedDict):
    # Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    # accounting row and its log lines.
    request_id: str
    cached: bool
    # Advisory request weight (relative compute cost). 1 for simple reads; higher for heavier endpoints. Not a
    # credit/price.
    cost: int


class EdgeHunterSignalsResponseMeta(_EdgeHunterSignalsResponseMetaRequired, total=False):
    """meta on GET /api/v1/edge-hunter with view=signals: the ResponseMeta fields, then the ranking,
    directional and category-skill provenance."""
    # Cache age in seconds. Omitted when the response was not cached, and also when it was cached but its age
    # cannot be established (an entry stored before its cache carried a computed instant). Never a placeholder: an
    # ...
    cache_age_s: int
    # Directional evidence provenance for Edge Hunter signals collections. The default board carries this
    # provenance in data.directional_source and omits this optional meta field.
    directional_source: Literal["live", "degraded"] | str
    # Ranking evidence provenance for Edge Hunter signals collections. The default board carries this
    # clock/provenance in data.ranking_source and omits this optional meta field.
    ranking_source: Literal["live", "db_only"] | str
    # Whole filtered snapshot category-evidence status before pagination. Operational live always remains partial
    # source coverage.
    category_skill_source: Literal["live", "partial", "degraded", "unavailable"] | str
    category_skill_model_version: str
    category_skill_taxonomy_version: str
    category_skill_platform: Literal["polymarket"]
    category_skill_scope: Literal["observed_goldsky_primary_taker_fill"]
    category_skill_source_coverage: Literal["partial_whale_threshold_fills", "graded_wallet_fills"] | str
    # Format: date-time.
    category_skill_observation_started_at: str
    # Whole-model operational readiness captured with the category model snapshot. Present on category-enriched
    # responses even when the filtered signal list is empty. When true, category_skill_source is degraded and Edge
    # ...
    category_skill_model_operationally_degraded: bool
    category_skill_status_counts: EdgeHunterSignalsResponseMetaCategorySkillStatusCounts
    # SHA-256 of the funded signal membership/order/rank/cursor vector immediately before category-skill
    # enrichment. Edge Hunter signals view only.
    category_skill_base_payload_hash: str
    # Independent SHA-256 recomputation over the same base fields immediately after category-skill enrichment.
    # Equality with category_skill_base_payload_hash proves category-skill enrichment did not change funded
    # inputs. Edge ...
    category_skill_enriched_base_payload_hash: str


class EdgeHunterSignalsResponseMetaCategorySkillStatusCounts(TypedDict):
    live: int
    insufficient: int
    stale: int
    unknown: int
    degraded: int


class _EdgeHunterObservationsResponseRequired(TypedDict):
    object: Literal["list"]
    view: Literal["observations"]
    data: list[EdgeHunterObservation]
    has_more: bool
    # Pass as cursor for the next page. Always sent; null on the last page.
    next_cursor: str | None
    # Completion time of the shared observation snapshot pinned by the cursor. Format: date-time.
    snapshot_as_of: str
    # True when an operational failure or unknown provider-board, holder, directional, reconciliation, or internal
    # completeness state made this snapshot partial. This is snapshot-wide and can retain degradation that the ...
    degraded: bool
    # Sorted, deduplicated causes from the canonical all-sports generation, unchanged by category, cohort or
    # selectors; with admission=most_held_48h, from that selection's generation. Empty exactly when degraded is
    # false. ...
    degradation_reasons: list[EdgeHunterObservationDegradationReason]
    coverage: EdgeHunterObservationCoverage
    funnel: EdgeHunterFunnelReport
    meta: ResponseMeta


class EdgeHunterObservationsResponse(_EdgeHunterObservationsResponseRequired, total=False):
    """Full Edge Hunter observations list envelope. Required degradation_reasons explains the source-
    generation verdict; required coverage distinguishes source input, intentional capacity exclusions,
    source emissions, incomplete holder scans, selection and the returned page. The view literal
    distinguishes advanced collections, including empty pages."""
    # Normalized axes requested with a selector or category; omitted on an unselected default read.
    selection: EdgeHunterSelection
    # Echoes the opt-in admission rule a request named; omitted on a default read. When present, data, funnel,
    # coverage, degraded and degradation_reasons describe that selection, not the default one.
    admission: Literal["most_held_48h", "most_held_48h_by_type", "most_held_48h_min_25_usd"] | str
    # cohort=wider_holder only, for the default selection and for each admission, each selection its own: markets
    # that had a wider_holder card in an earlier snapshot of the same selection, have none in this one, and have
    # not ...
    departures: list[EdgeHunterObservationDeparture]
    # The ranked_at of the view=signals snapshot whose listed markets this snapshot excluded from wider_holder as
    # primary_slate_candidate. The refresh that computed this snapshot read it as it started, so it can be one ...
    signals_as_of: str | None
    # admission=most_held_48h and most_held_48h_by_type only: for each sport in the response's category scope that
    # most_held_48h admitted a market in, the last market it admitted in the same snapshot (the 8th when 8 are ...
    most_held_48h_cutoffs: list[EdgeHunterMostHeld48hCutoff]
    # With place_exits_since only: the selection's place stays that ended before kickoff at or after
    # place_exits_since, newest left_at first, each with why it ended. Unlike departures, an exit stays readable
    # after the game ...
    place_exits: list[EdgeHunterObservationPlaceExit]


class _EdgeHunterObservationRequired(TypedDict):
    # The side profitable wallets hold, as a provider-backed display label. Canonical spelling of piled_side
    # (#16310), same value: when provider group context is unavailable it may remain a bare Yes/No/Over/Under, so
    # do not ...
    side: str | None
    # Recorded side backing score; higher values indicate stronger backing. It counts the piled side's S and A
    # wallets and their share of S and A money; B wallets appear in b_count but are not counted.
    backing_score: float
    # Signed share of graded money on the side, in [-1, 1]. Canonical spelling of smart_score (#16309, #16310),
    # same value.
    side_share: float
    # Raw Polymarket condition id.
    condition_id: str
    # Provider-backed Polymarket CLOB token id for the piled outcome. Rows without a verified token terminate
    # before emission.
    token_id: str
    # Canonical sport bucket.
    category: EdgeHunterSport
    # Raw provider category as stored.
    raw_category: str | None
    # Provider-backed market title.
    title: str
    event_slug: str | None
    # Provider event id when available.
    event_id: str | None
    # Provider parent-event id used as the first event-cap identity when available.
    parent_event_id: str | None
    # Provider-backed kickoff time in UTC. Format: date-time.
    game_start_time: str
    # UTC instant when this row finished provider/holder evaluation. Format: date-time.
    observed_at: str
    # Source cohort or additive projection view. emerging_pile is projected from wider_holder after source
    # computation, overlaps its funnel denominator, and uses the source row's directional evidence.
    cohort: Literal["wider_holder", "in_play", "emerging_pile"] | str
    # Which evaluation place in its sport the row took this refresh. most_held: a wider_holder place for up to 8
    # markets per sport kicking off within 24 hours, most graded holders first, kept until kickoff while the
    # holder ...
    admitted_by: Literal["most_held", "soonest_kickoff", "most_held_48h", "most_held_48h_by_type", "most_held_48h_min_25_usd"] | str
    # Always true. This row must not be routed to an order executor.
    observation_only: Literal[True]
    # Nullable provider-backed piled-outcome display label. When provider group context is unavailable, it may
    # remain a bare Yes/No/Over/Under; do not use it alone as participant identity. Deprecated (#16310): `side` is
    # the ...
    piled_side: str | None
    # Provider binary-column selector: 0 selects outcome_yes/token_id_yes; 1 selects outcome_no/token_id_no. It
    # does not identify home/away or a participant. Use piled_side together with title/event context for display.
    piled_outcome_index: Literal[0, 1] | int
    # Aggregate piled-side market midpoint recorded at observed_at. This is an observation price mark, not a
    # wallet entry cost.
    backed_price: float
    # Piled-side graded-holder dollar concentration.
    sharp_pct: float
    # Raw graded-holder USD on the piled outcome.
    backed_sharp_usd: float
    s_count: int
    a_count: int
    b_count: int
    # Piled-side S and A wallets holding at least $25 net value (s_count + a_count). B wallets are listed in
    # b_count and not counted; before late November 2026 this count added b_count.
    graded_holders: int
    top_grade: Literal["S", "A", "B"] | str
    # Canonical signed holder-pile score. Deprecated (#16310): `side_share` is the canonical spelling and carries
    # the same value; this key stays on the wire.
    smart_score: float
    # Cumulative provider taker volume in shares, not cash or dollars.
    volume: float
    # Recorded conviction score; higher values indicate stronger conviction. It counts the piled side's S and A
    # wallets and their share of S and A money; B wallets appear in b_count but are not counted.
    conviction_score: float
    # Whether the provider holder page came from the shared cache or a live provider read.
    provider_read_source: Literal["cached", "live"] | str
    # True only when the provider page read for each outcome token listed every holder of that token. Observation
    # collection reads one 100-row page per token; a token with more holders stays incomplete. False means holder
    # ...
    holder_scan_complete: bool
    # Proven provider holder observation time. A warm cache hit uses only the original provider completion time
    # from its companion metadata, never cache-read time. A wider_holder or emerging_pile row whose holder read
    # did not ...
    holder_snapshot_at: str | None
    # Truthful state of the directional read, which classifies each graded holder by its fresh synced legs across
    # the game's markets and, when holder_scan_complete is true, by Polymarket's currentValue on both outcomes of
    # ...
    directional_status: Literal["available", "unknown_ungrouped", "unknown_stale", "unavailable"] | str
    one_way_holder_count: int | None
    hedged_holder_count: int | None
    one_way_graded_usd: float | None
    directional_confidence: float | None
    # Recorded side ordering score; higher values sort first. Like conviction_score, it counts S and A wallets,
    # not B wallets.
    directional_rank_score: float
    # 1-based rank within this observation cohort and snapshot: directional_rank_score descending, then
    # conviction_score descending, then category and condition_id. Admission decides which markets a response
    # holds, not their ...
    rank: int
    # Required nullable frozen metadata context. Null only during the legacy-generation transition; selected reads
    # require sidecar readiness and fail closed with 503 instead.
    market_context: EdgeHunterMarketContext | None
    # S and A graded wallets in the 0xinsider index holding either outcome of the market, as the stored market
    # universe last counted them. It leaves out B wallets (counted before late November 2026) and the wallets the
    # index ...
    indexed_graded_holders: int | None
    # The Polymarket protocol the market trades on, Gamma's market version: v1 (CTF, ConditionalTokens) or v2
    # (Protocol V2). Read from the condition id, the same value GET /api/v1/markets/settled serves. On a v2 market
    # every ...
    protocol_version: Literal["v1", "v2"] | str


class EdgeHunterObservation(_EdgeHunterObservationRequired, total=False):
    """One explicitly observation-only holder-pile measurement. It is evidence for cohort evaluation, not
    an execution instruction, and is isolated from the funded Edge Hunter signals view."""
    # admission=most_held_48h and most_held_48h_by_type only: the market's 1-based place in its sport's
    # most_held_48h admission order, every market type ranked together, from the same refresh that admitted the
    # row. The order ...
    most_held_48h_position: int | None
    # admission=most_held_48h_min_25_usd only: of indexed_graded_holders, the S and A graded wallets whose
    # position in the market is worth $25 or more, both outcomes together, at the value the 0xinsider index last
    # read for ...
    indexed_graded_holders_min_25_usd: int


EdgeHunterSport = Union[Literal["Basketball", "Football", "Baseball", "Hockey", "MMA", "Boxing", "Soccer", "Cricket", "Golf", "Tennis", "Esports", "Racing", "Table Tennis", "Pickleball", "Sports"], str]


class EdgeHunterObservationDegradationReason(TypedDict):
    """One observed cause of operational degradation in the canonical all-sports observation generation.
    Reasons are independent of the one-terminal-per-input funnel and remain unchanged through category,
    cohort and selector projection. Intentional capacity limits and an unconfigured upcoming source are
    not degradation reasons."""
    # Recorded producer cause. holder_scan_incomplete is retired and no longer emitted: the one-page holder read
    # is an intentional bound, disclosed by each row's holder_scan_complete and by
    # coverage.incomplete_holder_markets, ...
    reason: Literal["holder_scan_incomplete", "live_source_stale", "directional_unavailable", "funnel_unreconciled", "board_live_unavailable", "board_upcoming_unavailable", "provider_unavailable", "holder_deadline_unavailable", "holder_computation_unavailable", "missing_stored_market", "price_unavailable", "in_play_stale_observed", "in_play_directional_unavailable", "internal_unclassified", "board_source_unavailable", "board_deadline_unavailable"] | str
    # Canonical sport for the recorded cause; null only for generation-wide evidence without a sport attribution.
    sport: str | None


class EdgeHunterObservationCoverage(TypedDict):
    """Measured coverage of the frozen canonical observation generation and this requested page. For sports
    and esports reads, the first four counts remain global through category, cohort and all selectors;
    with admission=most_held_48h they count that selection's generation, where every wider_holder
    candidate it did not take is capacity_limited. They are neither a census of all provider markets nor
    a count of successfully evaluated holders. Selected and returned counts describe the requested
    projection. An unmappable legacy category synthesizes a zero-work empty generation with all six
    counts zero ..."""
    # Sum of canonical source-generation funnel input across all sports, before category, cohort or selector
    # projection.
    input_markets: int
    # Canonical source-generation input assigned capacity_limited. These markets were intentionally outside the
    # bounded holder-work admission and are not missing emitted rows. It includes the admitted pregame
    # wider_holder ...
    capacity_limited_markets: int
    # All wider_holder and in_play observations emitted in the canonical source generation, before cohort,
    # category or selector projection. Emerging pile is an overlapping projection and does not add source
    # emissions.
    emitted_observations: int
    # Canonical source-generation markets whose attempted holder scan did not establish complete coverage,
    # including incomplete scans that did not emit an observation. Collection reads one 100-row page per token, so
    # a market ...
    incomplete_holder_markets: int
    # Observations matching the requested cohort, category, selectors and applicable pinned projection cutoff
    # before pagination.
    selected_observations: int
    # Observation rows on this page; equals data.length.
    returned_observations: int


class EdgeHunterFunnelReport(TypedDict):
    """Per-sport accountable funnel for the full observation snapshot, returned on every page."""
    sports: list[EdgeHunterSportFunnelReport]


class EdgeHunterSportFunnelReport(TypedDict):
    """Independent sports-board supply plus stored-universe terminal accounting for one canonical sport."""
    sport: EdgeHunterSport
    # Unique condition ids independently visible on the provider-first sports board.
    board_input: int
    # Whether the always-applicable live-board source completed as available. False can mean a completed source
    # failure (board_source_unavailable) or live-board work missing an internal configured-scope deadline or the
    # outer ...
    board_live_available: bool
    # Whether a provider-backed upcoming-board source is configured and applicable for this sport. False means not
    # applicable, not provider failure.
    board_upcoming_configured: bool
    # Whether every configured upcoming-board scope completed as available. False with
    # board_upcoming_configured=false means not applicable. When board_upcoming_configured is true and this flag
    # is false, read ...
    board_upcoming_available: bool
    # Why the upcoming-board source is (un)available. Board supply is one canonical-sport union: the bare category
    # owns live truth and every configured composed league scope contributes upcoming rows; folded leagues without
    # a ...
    board_upcoming_status: Literal["unknown", "not_configured", "available", "capacity_limited", "source_unavailable", "cold_unavailable", "deadline_unavailable"] | str
    # Configured upcoming scopes that did not complete as available. Values are category, a provider league tag
    # slug (nfl, cfb, nba, wnba, euroleague-basketball, ncaa-basketball, cwbb, bkbsl, nhl, mls, valorant, ...
    board_upcoming_unavailable_scopes: list[Literal["category", "nfl", "cfb", "nba", "wnba", "euroleague-basketball", "ncaa-basketball", "cwbb", "bkbsl", "nhl", "mls", "valorant", "league-of-legends", "counter-strike-2", "dota-2", "registry", "union", "wave"] | str]
    # Stored-universe rows plus provider-board rows missing from storage.
    input: int
    # Sparse counts over the closed 26-value terminal vocabulary: outside_horizon, resolved, provider_closed,
    # provider_excluded, invalid_market, missing_token, missing_stored_market, not_provider_live, ...
    terminals: dict[str, int]
    # Sum of every sparse terminal count.
    terminal_total: int
    # True exactly when input equals terminal_total.
    reconciled: bool


class EdgeHunterObservationDeparture(TypedDict):
    """A market whose wider_holder card left this selection before kickoff, with why it left."""
    # Raw Polymarket condition id.
    condition_id: str
    event_slug: str | None
    # Canonical sport bucket the departed card carried.
    category: EdgeHunterSport
    # The departed card's admitted_by: the response's admission on an admission response.
    admitted_by: Literal["most_held", "soonest_kickoff", "most_held_48h", "most_held_48h_by_type", "most_held_48h_min_25_usd"] | str
    # Kickoff the departed card carried, in UTC. The entry leaves the list once it passes. Format: date-time.
    game_start_time: str
    # The departed card's observed_at: when its last evaluation finished. Format: date-time.
    last_observed_at: str
    # snapshot_as_of of the first snapshot of this selection without the card. Format: date-time.
    departed_at: str
    # Why the market has no card: its terminal in this selection's funnel in the snapshot it left, and while that
    # terminal reports a read that did not finish (holder_deadline_unavailable, provider_unavailable, ...
    reason: EdgeHunterObservationTerminalReason


# Closed 26-value terminal-reason vocabulary for the accountable Edge Hunter observation funnel. capacity_limited
# is intentional bounded provider-work admission and does not itself set the snapshot degraded.
# board_source_unavailable is a completed board-source failure; board_deadline_unavailable ...
EdgeHunterObservationTerminalReason = Union[Literal["outside_horizon", "resolved", "provider_closed", "provider_excluded", "invalid_market", "missing_token", "missing_stored_market", "not_provider_live", "board_source_unavailable", "board_deadline_unavailable", "primary_slate_candidate", "zero_indexed_holder_research", "capacity_limited", "provider_unavailable", "holder_deadline_unavailable", "holder_computation_unavailable", "holder_scan_incomplete", "no_current_graded_holder", "split_holder_pile", "game_conflict", "price_unavailable", "wider_holder_emitted", "in_play_emitted", "in_play_stale_observed", "in_play_directional_unavailable", "internal_unclassified", "price_at_ceiling"], str]


class _EdgeHunterMostHeld48hCutoffRequired(TypedDict):
    # Canonical sport bucket, as on a row's category.
    sport: str
    # The market's place in the sport's most_held_48h admission order, which is the number of markets
    # most_held_48h admitted in the sport: 8 when the sport has 8 to admit.
    position: int
    # The market. It may have no card in an admission=most_held_48h response when its holder read ended without
    # one (a split pile, no read).
    condition_id: str
    # The first ranking value: S and A graded wallets in the 0xinsider index holding either outcome, without
    # market makers, arbitrage bots, two-sided traders or in-play traders with a pre-game loss, as on a row's ...
    indexed_graded_holders: int
    # The second ranking value, as on a row's volume. null only for a market without a stored volume, which the
    # ranking never holds: such a market counts as invalid_market.
    volume: float | None
    # The third ranking value: of two markets with equal holders and volume, the earlier kickoff ranks first, then
    # the lower condition_id. Format: date-time.
    game_start_time: str


class EdgeHunterMostHeld48hCutoff(_EdgeHunterMostHeld48hCutoffRequired, total=False):
    """One sport's most_held_48h cutoff: the last market the selection admitted and the values it was
    ranked by."""
    # admission=most_held_48h_min_25_usd only: the first ranking value of that selection, the market's
    # indexed_graded_holders_min_25_usd; volume and game_start_time follow it. Omitted on the other admissions,
    # which rank by ...
    indexed_graded_holders_min_25_usd: int


class EdgeHunterObservationPlaceExit(TypedDict):
    """A market's stay in a most-held selection's places that ended before kickoff, with why it ended."""
    # Raw Polymarket condition id.
    condition_id: str
    event_slug: str | None
    # Canonical sport bucket.
    category: str
    # Provider market type when the market entered, as market_context.market_type.
    market_type: str | None
    # Kickoff, in UTC. Format: date-time.
    game_start_time: str
    # snapshot_as_of of the first snapshot that held the market in the selection's places. Format: date-time.
    entered_at: str
    # The count the selection ranked the market by when it entered: indexed_graded_holders, or
    # indexed_graded_holders_min_25_usd on admission=most_held_48h_min_25_usd. A stay that entered before late
    # November 2026 carries its ...
    entered_holders: int
    # Its most_held_48h_position when it entered; null when it had none.
    entered_position: int | None
    # snapshot_as_of of the first snapshot that computed the selection for the market's scope without it. Later
    # than the real exit by any refresh that was not published. Format: date-time.
    left_at: str
    # The same count in that snapshot; null when the market was no longer in the stored market universe.
    left_holders: int | None
    # Its most_held_48h_position in that snapshot; null when it had none.
    left_position: int | None
    # Why the stay ended, in the funnel's names: capacity_limited when more-held markets took the places,
    # provider_excluded when the provider stopped its game or its price is decided, primary_slate_candidate when
    # view=signals ...
    reason: EdgeHunterObservationTerminalReason | None
    # The backed outcome midpoint price the wider_holder card last showed during this stay before it ended. null
    # when the stay emitted no card, when the previous card ledger was unavailable, or for exits recorded before
    # this ...
    price: float | None
    # The backed outcome label the wider_holder card last showed during this stay before it ended. null when the
    # stay emitted no card, when the previous card ledger was unavailable, or for exits recorded before this field
    # ...
    side: str | None


class ExportJobCancelledEvent(TypedDict):
    """Fires when an owner's asynchronous trader export stops because its owner cancelled it."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["export_job_cancelled"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: ExportJobCancelledData


class ExportJobCancelledData(TypedDict):
    """`export_job_cancelled` data: the owner's export stopped because its owner cancelled it."""
    job_id: int
    status: Literal["cancelled"]
    format: str
    next_action: Literal["resubmit"]


class ExportJobExpiredEvent(TypedDict):
    """Fires when an owner's completed trader export reaches its retention boundary."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["export_job_expired"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: ExportJobExpiredData


class ExportJobExpiredData(TypedDict):
    """`export_job_expired` data: the owner's ready export passed retention."""
    job_id: int
    status: Literal["expired"]
    format: str
    next_action: Literal["resubmit"]


class ExportJobFailedEvent(TypedDict):
    """Fires when an owner's asynchronous trader export reaches a terminal failed state."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["export_job_failed"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: ExportJobFailedData


class ExportJobFailedData(TypedDict):
    """`export_job_failed` data: the owner's asynchronous export reached a terminal failure."""
    job_id: int
    status: Literal["failed"]
    format: str
    next_action: Literal["resubmit"]
    failure_reason: str


class ExportJobReadyEvent(TypedDict):
    """Fires when an owner's asynchronous trader export is ready to download."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["export_job_ready"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: ExportJobReadyData


class ExportJobReadyData(TypedDict):
    """`export_job_ready` data: the owner's asynchronous export can be downloaded. Download authorization
    stays on the status and download routes."""
    job_id: int
    status: Literal["ready"]
    format: str
    next_action: Literal["download"]
    total_trades: int | None
    processed_trades: int | None
    # Artifact size in bytes.
    file_size: int | None
    # Format: date-time.
    data_as_of: str | None


class InsiderRadarFlagRaisedEvent(TypedDict):
    """Fires the first time a trade's suspicion score crosses the flag threshold. Deprecated spelling of
    suspicious_trade_flagged: until its sunset on 2027-02-01 (#29352), an endpoint registered under this
    name keeps receiving `type: insider_radar_flag_raised`; subscribe to suspicious_trade_flagged
    instead."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["insider_radar_flag_raised"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: SuspiciousTradeFlaggedData


class _SuspiciousTradeFlaggedDataRequired(TypedDict):
    # Numeric id of the flagged trade, a JSON number. It is the `id` that `GET /api/v1/large-trades/{id}` accepts.
    trade_id: int
    # Address of the wallet that made the trade.
    wallet: str
    # 0xinsider's numeric id for the wallet.
    trader_id: int
    # Polymarket condition id of the market.
    condition_id: str
    # The suspicion score, 0 to 100, that crossed the threshold.
    suspicion_score: float
    # The scoring track that raised the flag.
    track: Literal["whale", "fresh_conviction", "sliced_position"] | str
    # Outcome side the flagged fill took.
    side: Literal["yes", "no"] | str
    # Share count of the flagged fill.
    size: float
    # Fill price of the flagged trade.
    price: float


class SuspiciousTradeFlaggedData(_SuspiciousTradeFlaggedDataRequired, total=False):
    """`suspicious_trade_flagged` data (Pro and Max): a trade's suspicion score crossed the flag threshold
    for the first time. The deprecated spelling `insider_radar_flag_raised` delivers the same object
    until its sunset on 2027-02-01 (#29352)."""
    # Fill direction on the outcome leg in `side` (`BUY` or `SELL`). Present on every new event; omitted on
    # redeliveries of stored webhook payloads recorded before this field shipped.
    trade_side: Literal["BUY", "SELL"] | str


class LargePositionsUpdatedEvent(TypedDict):
    """Fires when new large positions are detected or refreshed."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["large_positions_updated"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: LargePositionsUpdatedData


class LargePositionsUpdatedData(TypedDict):
    """`large_positions_updated` data: one large-positions refresh finished."""
    # Positions the refresh published.
    count: int


class LargeTradeInsertedV2Event(TypedDict):
    """One durable Polymarket large trade with a stable event ID and event-time trade facts. Filtered
    subscriptions receive matching trades without a follow-up feed request; replay uses GET
    /api/v1/events/feed/since with its own cursor."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["large_trade_inserted_v2"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: LargeTradeInsertedV2Data


class _LargeTradeInsertedV2DataRequired(TypedDict):
    # Stable identity of this trade's event. It equals the envelope `id`, and the `id` of the same event on `GET
    # /api/v1/events/feed/since`.
    event_id: str
    # Numeric id of the trade. `GET /api/v1/large-trades/{id}` accepts it.
    whale_alert_id: int
    # Polymarket condition id of the market.
    condition_id: str
    # 0xinsider's numeric id for the wallet.
    trader_id: int
    # Address of the wallet that made the trade.
    wallet: str
    # The wallet's grade when the event was published; `null` when it has none. A backfilled trade publishes hours
    # after it filled, so this can differ from `grade_at_trade`. `min_grade` filters on this field; ...
    grade: Literal["S", "A", "B", "C", "D", "F", None] | str | None
    # USD notional of the trade; decimal string.
    size_usd: str
    # Shares traded; decimal string.
    shares: str
    # Price paid per share; decimal string.
    price: str
    side: Literal["BUY", "SELL"] | str
    # Polymarket's index of the outcome traded.
    outcome_index: int
    # When the trade filled on Polymarket. The envelope's `created_at` is this instant. Format: date-time.
    traded_at: str
    platform: Literal["polymarket"]


class LargeTradeInsertedV2Data(_LargeTradeInsertedV2DataRequired, total=False):
    """`large_trade_inserted_v2` data (Pro and Max): one large trade, with the trade itself. The three
    amounts are decimal strings that keep the stored precision: parse them with a decimal library when
    the exact value matters. The endpoint's `trade_filters` decide which trades it receives."""
    # The grade the wallet held when the trade filled, the same fact as `trader.grade_at_trade` on `GET
    # /api/v1/large-trades`; `null` unless `grade_at_trade_status` is `graded`. `min_grade_at_trade` filters on
    # it.
    grade_at_trade: Literal["S", "A", "B", "C", "D", "F"] | str | None
    # `graded` when `grade_at_trade` holds the grade at the fill; `ungraded` when the wallet had no grade then;
    # `unknown` when it cannot be known, for a trade before 2026-09-19 23:00 UTC or while a grade change is ...
    grade_at_trade_status: Literal["graded", "ungraded", "unknown"] | str


class LargeTradesInsertedEvent(TypedDict):
    """Fires when new large trades are ingested. Successor spelling of whale_trades_inserted: the same
    event, delivered as `type: large_trades_inserted` to an endpoint that registered this name."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["large_trades_inserted"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: LargeTradesInsertedData


class LargeTradesInsertedData(TypedDict):
    """`large_trades_inserted` data (Pro and Max): new large trades were ingested. It carries a count and
    no trade; subscribe to `large_trade_inserted_v2` for the trade itself. The deprecated spelling
    `whale_trades_inserted` delivers the same object until its sunset on 2027-02-01 (#29352)."""
    # Large trades the producing batch admitted.
    count: int


class LiveSportsUpdatedEvent(TypedDict):
    """Fires on a bounded per-game pulse when a live game's scores, status, period or live/ended state
    moves. At most one delivery per game per 20 seconds; a live or ended transition is never coalesced
    away; the game clock alone never fires one."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["live_sports_updated"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: LiveSportsUpdatedData


class LiveSportsUpdatedData(TypedDict):
    """`live_sports_updated` data: one bounded pulse for one live game. A pulse fires when a material field
    moved since this game's previous delivered pulse (`scores`, `status`, `period`, `live`, `ended`), at
    most once per game per 20 seconds. A `live` or `ended` transition is exempt from that interval, and
    the game clock alone never fires a pulse. Suppressed frames are folded into the next pulse's
    `changed`, and its body carries the current state."""
    # The Polymarket event slug this game trades under.
    event_slug: str
    # Provider game id, or `null` when the frame carried none.
    game_id: str | None
    # League abbreviation, or `null`.
    league: str | None
    # Durable per-game pulse ordinal, increasing by one per delivered pulse. Deliveries are not ordered, so drop a
    # pulse whose version you already saw.
    version: int
    # Material fields that moved since this game's previous delivered pulse.
    changed: list[Literal["scores", "status", "period", "live", "ended"] | str]
    # Provider frame time, or `null` when the frame carried none. Never replaced with a local clock. Format: date-
    # time.
    observed_at: str | None
    # When the pulse was admitted. Format: date-time.
    published_at: str
    # Provider status text, or `null`.
    status: str | None
    # Provider period text ("Q3", "Map 2/3"), or `null`.
    period: str | None
    # Game clock, or `null`. Not a material field: it never fires a pulse on its own.
    clock: str | None
    # Provider live flag, or `null` when the frame carried none.
    live: bool | None
    # Whether the provider has marked this game final.
    ended: bool
    # Per-side scores, one line per team.
    scores: list[LiveSportsScoreEntry]
    # Esports `BoN` series token, or `null` on every other sport.
    series_format: str | None
    # Public game page. Re-read it after a gap instead of replaying pulses.
    snapshot_url: str


class MarketPriceMovedEvent(TypedDict):
    """Fires when a sports or esports market's outcome-0 midpoint moves at least your
    price_move_filters.min_move_cents over price_move_filters.window_seconds (60, 120, 300 or 900),
    measured from the Polymarket CLOB stream on a book with orders on both sides. At most one delivery
    per market per window: a later event inside the same window fires only for a larger move in the same
    direction. Carries the spread, the USD resting within 2 cents of the midpoint, the game's live
    state, and the large trades over the same window: all of them counted, and the ranked-wallet (grade
    A or better) flow among them; ..."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["market_price_moved"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: MarketPriceMovedData


class MarketSettledEvent(TypedDict):
    """Fires once per settled state when a sports or esports game market settles, the first time 0xinsider
    records Polymarket's resolution of it: usually within a few minutes. A market can settle in more
    than one state: a resolved oracle question with no winner yet, the same question with the winner
    Polymarket's ConditionalTokens contract paid on chain, and the provider's row with payouts; each
    state fires once, with its own settlement_id, except one naming the winner an earlier state named.
    Carries the game, its league, the market type, the outcome names and the settlement object the game
    markets ..."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["market_settled"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: MarketSettledData


class PickOfTheDayBackingExitedEvent(TypedDict):
    """Dormant (retired): published Pick of the Day selections keep backing_status set to active and retain
    entry_authorization through kickoff, so no new pick_of_the_day_backing_exited events are emitted.
    Read per-holder after_release states on GET /api/v1/pick-of-the-day for individual wallet changes
    after release."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["pick_of_the_day_backing_exited"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: PickOfTheDayBackingExitedData


class _PickOfTheDayBackingExitedDataRequired(TypedDict):
    backed_outcome_index: int
    backed_side: str
    backing_status: Literal["active", "exited_pregame"] | str
    category: str
    condition_id: str
    display_category: str
    # Format: date-time.
    exited_at: str
    holders_exited: int
    holders_remaining: int
    # Format: date-time.
    kickoff: str | None
    market_slug: str | None
    matchup: str
    permalink: str
    # Format: date.
    pick_date: str
    pick_id: int
    pick_rank: int
    # Format: date-time.
    published_at: str
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    release_price: float | None
    required_tier: Literal["free", "pro", "max"] | str
    season: int
    season_label: str
    season_year: int
    stake_units: float
    stake_units_display: str


class PickOfTheDayBackingExitedData(_PickOfTheDayBackingExitedDataRequired, total=False):
    """`pick_of_the_day_backing_exited` webhook data, also the `pick_of_the_day_backing_exited` frame on
    GET /api/v1/stream: a pending Pick of the Day selection's smart-money backing exited before kickoff
    and automated entry closed. Delivered only to active subscribers whose plan covers `required_tier`."""
    season_number: int


class PickOfTheDayPublishedEvent(TypedDict):
    """Fires once per slot when a Pick of the Day selection is published and sealed before kickoff.
    Delivered only to active endpoints whose owner plan covers required_tier: Pro and Max receive free
    and pro selections, and Max alone receives max selections."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["pick_of_the_day_published"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: PickOfTheDayPublishedData


class _PickOfTheDayPublishedDataRequired(TypedDict):
    backed_outcome_index: int
    backed_side: str
    category: str
    condition_id: str
    display_category: str
    # Format: date-time.
    kickoff: str | None
    market_slug: str | None
    matchup: str
    permalink: str
    # Format: date.
    pick_date: str
    pick_id: int
    pick_rank: int
    # Format: date-time.
    published_at: str
    release_price: float | None
    required_tier: Literal["free", "pro", "max"] | str
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    season: int
    season_label: str
    season_year: int
    stake_units: float
    stake_units_display: str


class PickOfTheDayPublishedData(_PickOfTheDayPublishedDataRequired, total=False):
    """`pick_of_the_day_published` webhook data, also the `pick_of_the_day_published` frame on GET
    /api/v1/stream: a Pick of the Day selection published and sealed before kickoff. Delivered only when
    the subscriber's plan covers required_tier (Pro and Max receive free and pro selections; Max alone
    receives max selections)."""
    season_number: int


class PickOfTheDaySettledEvent(TypedDict):
    """Fires once when a published Pick of the Day selection transitions from pending to a terminal outcome
    (win, loss or void). Settled selections are part of the public track record, so active Pro and Max
    endpoints receive every settled slot."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["pick_of_the_day_settled"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: PickOfTheDaySettledData


class _PickOfTheDaySettledDataRequired(TypedDict):
    backed_outcome_index: int
    backed_side: str
    category: str
    condition_id: str
    display_category: str
    # Format: date-time.
    kickoff: str | None
    market_slug: str | None
    matchup: str
    outcome: Literal["win", "loss", "void"] | str
    permalink: str
    # Format: date.
    pick_date: str
    pick_id: int
    pick_rank: int
    # Format: date-time.
    published_at: str
    release_price: float | None
    required_tier: Literal["free", "pro", "max"] | str
    # Format: date-time.
    settled_at: str
    unit_score: float | None
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    season: int
    season_label: str
    season_year: int
    stake_units: float
    stake_units_display: str


class PickOfTheDaySettledData(_PickOfTheDaySettledDataRequired, total=False):
    """`pick_of_the_day_settled` webhook data, also the `pick_of_the_day_settled` frame on GET
    /api/v1/stream: a published Pick of the Day selection transitioned from pending to win, loss or
    void. Delivered to active Pro and Max subscribers across all slots."""
    season_number: int


class PickOfTheDayWithdrawnEvent(TypedDict):
    """Fires once when a published Pick of the Day recommendation is withdrawn (for example after an
    explicit provider match cancellation). Active Pro and Max endpoints receive every withdrawn slot."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["pick_of_the_day_withdrawn"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: PickOfTheDayWithdrawnData


class _PickOfTheDayWithdrawnDataRequired(TypedDict):
    backed_outcome_index: int
    backed_side: str
    category: str
    condition_id: str
    display_category: str
    # Format: date-time.
    kickoff: str | None
    market_slug: str | None
    matchup: str
    permalink: str
    # Format: date.
    pick_date: str
    pick_id: int
    pick_rank: int
    # Format: date-time.
    published_at: str
    release_price: float | None
    required_tier: Literal["free", "pro", "max"] | str
    withdrawal_reason: Literal["provider_game_cancelled", "published_after_kickoff"] | str
    # Format: date-time.
    withdrawn_at: str
    rarity: Literal["epic", "legendary", "mythic", "sharp"] | str
    season: int
    season_label: str
    season_year: int
    stake_units: float
    stake_units_display: str


class PickOfTheDayWithdrawnData(_PickOfTheDayWithdrawnDataRequired, total=False):
    """`pick_of_the_day_withdrawn` webhook data, also the `pick_of_the_day_withdrawn` frame on GET
    /api/v1/stream: a published Pick of the Day recommendation was withdrawn. Delivered to active Pro
    and Max subscribers across all slots."""
    season_number: int


class SharpMoneyFlowDetectedEvent(TypedDict):
    """Fires when ranked-trader net flow on a market crosses the sharp-money flow threshold (up or down).
    Successor spelling of smart_money_flow_detected: the same event, delivered as `type:
    sharp_money_flow_detected` to an endpoint that registered this name."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["sharp_money_flow_detected"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: SharpMoneyFlowDetectedData


class SharpMoneyFlowDetectedData(TypedDict):
    """`sharp_money_flow_detected` data (Pro and Max): ranked-trader net flow on a market crossed the
    threshold. The deprecated spelling `smart_money_flow_detected` delivers the same object until its
    sunset on 2027-02-01 (#29352)."""
    # Polymarket condition id of the market.
    condition_id: str
    # Signed ranked-trader net flow in USD over `window`: positive is net into YES, negative net into NO.
    net_flow_usd: float
    # Absolute value of `net_flow_usd`, the magnitude compared with the threshold.
    abs_net_flow_usd: float
    # `yes` when `net_flow_usd` is 0 or more, else `no`.
    dominant_side: Literal["yes", "no"] | str
    # Minimum trader grade included in the flow.
    grade_floor: Literal["S", "A", "B", "C", "D", "F"] | str
    # Ranked-trader large fills that make up the flow.
    whale_trade_count: int
    # Window the flow was aggregated over, for example `24h`.
    window: str


class SmartMoneyFlowDetectedEvent(TypedDict):
    """Fires when ranked-trader net flow on a market crosses the sharp-money flow threshold (up or down).
    Deprecated spelling of sharp_money_flow_detected: until its sunset on 2027-02-01 (#29352), an
    endpoint registered under this name keeps receiving `type: smart_money_flow_detected`; subscribe to
    sharp_money_flow_detected instead."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["smart_money_flow_detected"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: SharpMoneyFlowDetectedData


class SuspiciousTradeFlaggedEvent(TypedDict):
    """Fires the first time a trade's suspicion score crosses the flag threshold. Successor spelling of
    insider_radar_flag_raised: the same event, delivered as `type: suspicious_trade_flagged` to an
    endpoint that registered this name."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["suspicious_trade_flagged"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: SuspiciousTradeFlaggedData


class TraderSyncedEvent(TypedDict):
    """Fires after a tracked trader finishes syncing and has a fresh grade. Successor spelling of
    whale_trader_synced: the same event, delivered as `type: trader_synced` to an endpoint that
    registered this name."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["trader_synced"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: TraderSyncedData


class TraderSyncedData(TypedDict):
    """`trader_synced` data: a tracked wallet finished a sync pass and has a fresh grade. The deprecated
    spelling `whale_trader_synced` delivers the same object until its sunset on 2027-02-01 (#29352)."""
    # 0xinsider's numeric id for the wallet.
    trader_id: int
    # Proxy wallet address.
    wallet: str


class WalletGradeChangedEvent(TypedDict):
    """Fires when a wallet's grade transitions on a Pass-2 re-grade."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["wallet_grade_changed"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: WalletGradeChangedData


class WalletGradeChangedData(TypedDict):
    """`wallet_grade_changed` data (Pro and Max): a tracked wallet's grade moved on a re-grade."""
    # Lowercased proxy wallet address.
    wallet: str
    # 0xinsider's numeric id for the wallet.
    trader_id: int
    # The grade before the move. Never equal to `new_grade`.
    old_grade: Literal["S", "A", "B", "C", "D", "F"] | str
    new_grade: Literal["S", "A", "B", "C", "D", "F"] | str
    # `upgrade` when `new_grade` is better than `old_grade`, else `downgrade`.
    direction: Literal["upgrade", "downgrade"] | str
    # Cohort skill index that drove the grade, 0 to 1.
    skill_index: float
    # The new grade's sort key, not a rating out of 100: the cohort percentile times 100, held inside the new
    # grade's band.
    final_score: float
    # The ranking date of the re-grade. Format: date.
    date: str


class WhaleTraderSyncedEvent(TypedDict):
    """Fires after a tracked trader finishes syncing and has a fresh grade. Deprecated spelling of
    trader_synced: until its sunset on 2027-02-01 (#29352), an endpoint registered under this name keeps
    receiving `type: whale_trader_synced`; subscribe to trader_synced instead."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["whale_trader_synced"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: TraderSyncedData


class WhaleTradesInsertedEvent(TypedDict):
    """Fires when new large trades are ingested. Deprecated spelling of large_trades_inserted: until its
    sunset on 2027-02-01 (#29352), an endpoint registered under this name keeps receiving `type:
    whale_trades_inserted`; subscribe to large_trades_inserted instead."""
    # Stable event id, identical across retries of the same logical event.
    id: str
    type: Literal["whale_trades_inserted"]
    # When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it
    # is not the time of the attempt. Format: date-time.
    created_at: str
    data: LargeTradesInsertedData


# Any webhook delivery body, discriminated by its type key.
WebhookEvent = Union[ExportJobCancelledEvent, ExportJobExpiredEvent, ExportJobFailedEvent, ExportJobReadyEvent, InsiderRadarFlagRaisedEvent, LargePositionsUpdatedEvent, LargeTradeInsertedV2Event, LargeTradesInsertedEvent, LiveSportsUpdatedEvent, MarketPriceMovedEvent, MarketSettledEvent, PickOfTheDayBackingExitedEvent, PickOfTheDayPublishedEvent, PickOfTheDaySettledEvent, PickOfTheDayWithdrawnEvent, SharpMoneyFlowDetectedEvent, SmartMoneyFlowDetectedEvent, SuspiciousTradeFlaggedEvent, TraderSyncedEvent, WalletGradeChangedEvent, WhaleTraderSyncedEvent, WhaleTradesInsertedEvent]
