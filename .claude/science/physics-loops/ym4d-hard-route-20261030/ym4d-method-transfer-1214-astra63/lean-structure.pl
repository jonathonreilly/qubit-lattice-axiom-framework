use strict;
use warnings;
use utf8;
use open qw(:std :encoding(UTF-8));
use FindBin;
chdir "$ENV{HOME}/ym4d-lead/papers/openai-math-2026-12-14/repo/lean" or die $!;
my $dir=$FindBin::Bin;
open my $paths,"<","$dir/modules.txt" or die $!;
open my $edges,">","$dir/module-edges.tsv" or die $!;
open my $decl,">","$dir/decls.tsv" or die $!;
open my $words,">","$dir/token-lines.tsv" or die $!;
my (%idx,%all,%outside,%types);
my $lines=0;
while(my $path=<$paths>){
  chomp $path;
  (my $module=$path)=~s/\.lean$//;
  $module =~ s{/}{.}g;
  $all{$module}=1;
  open my $file,"<",$path or die $!;
  my $i=0;
  while(<$file>){
    ++$i; ++$lines;
    if(/^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(\S+)/){
       print $edges "$module\t$i\t$1\n";
       push @{$idx{$module}},$1;
    }
    if(/^\s*(?:@\[.*?\]\s*)?(?:(?:private|public|protected|noncomputable|unsafe|partial|scoped|local|nonrec)\s+)*(theorem|lemma|structure|class|def|abbrev|inductive|instance|axiom|opaque)\s+(\S+)/) {
      print $decl "$module\t$i\t$1\t$2\n";
      $types{$1}++;
    }
    if(/\b(?:sorry|admit|axiom|native_decide|ofReduceBool|ofReduceNat|run_tac)\b/){
      print $words "$module\t$i\t$_";
    }
  }
  close $file or die $!;
}
close $paths;
close $edges or die $!;
close $decl or die $!;
close $words or die $!;
print "text matches only, no elaboration. Files ",scalar(keys %all),", lines $lines\n";
for my $type (sort keys %types) {print "$type $types{$type}\n"}
for my $root (qw(Main GCD FermatLastTheorem SpectralBound.Inequality Signatures Cyclic.Bridge Pair TwoCubes.Main Edwards.Main Mordell.Signature34 Klein.Signature347)){
  my @stack=("OAI.NumberTheory.Beal.$root"); my (%in,%out);
  while(@stack){
    my $name=pop @stack;
    next if $in{$name};
    if(!$all{$name}){$out{$name}=1;$outside{$name}=1;next}
    $in{$name}=1;
    push @stack,@{$idx{$name} // []};
  }
  print "$root\t",scalar(keys %in)," files under Beal, ",scalar(keys %out)," distinct direct external imports from that closure\n";
  if($root eq 'Main' || $root eq 'FermatLastTheorem'){
     for my $name (sort keys %all){print "$root unreached $name\n" unless $in{$name}}
  }
}
open my $ofh,">","$dir/imports-outside.txt" or die $!;
for my $name (sort keys %outside){print $ofh "$name\n"}
close $ofh or die $!;

