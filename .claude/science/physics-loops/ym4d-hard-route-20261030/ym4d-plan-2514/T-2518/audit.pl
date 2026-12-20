use strict;
use warnings;
use utf8;
use open qw(:std :encoding(UTF-8));
use FindBin;
chdir $FindBin::Bin or die $!;
sub readfile {
  my ($name) = @_;
  open my $fh, '<', $name or die "$name $!";
  local $/;
  my $out = <$fh>;
  close $fh or die $!;
  return $out;
}
my $doc = readfile('../astra-T.md');
my $code = readfile('Trace.lean');
my @thms = $code =~ /^theorem (\w+)/mg;
my @checks = $code =~ /^#print axioms (\w+)/mg;
die "mismatched prints" if "@thms" ne "@checks";
die "prohibited proof" if $code =~ /\b(?:sorry|native_decide|admit|axiom)\b/;
my $log = readfile('final.log');
my @imp = $log =~ /^'Trace2518\.(\w+)' /mg;
die "kernel log mismatch" if "@thms" ne "@imp" or $log =~ /sorryAx|\berror\b|\bwarning\b/;
print scalar(@thms)," theorems, matching kernel outputs\n";
for my $run (qw(first pass geometry final)) {
  my $pre = readfile("$run.pre");
  my ($free) = $pre =~ /percentage: (\d+)%/;
  die "preflight" unless $free >= 40 && $pre =~ /Lean 0 Lake 0/ && $pre =~ /4\.36\.0/;
  my $data = readfile("$run.log");
  die "quote" unless index($doc,"~~~text\n".$data."~~~")>=0;
  print "$run: preflight $free percent free, verbatim log OK\n";
}
my @eq = $doc =~ /\\tag\{(\d+)\}/g;
die "equation sequence @eq" unless "@eq" eq join(" ",1..31);
print "equations 1 through 31\n";
my @a = $doc =~ /\\\[/g;
my @b = $doc =~ /\\\]/g;
die "display" if @a != @b;
my @c = $doc =~ /\\\(/g;
my @d = $doc =~ /\\\)/g;
die "inline" if @c != @d;
die "ending" unless $doc =~ /\nRESULT: [^\n]+\n\z/;
print "delimiter counts match, RESULT last\n";
